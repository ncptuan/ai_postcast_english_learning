"""Podcast video in chalk: the same board as the lesson, and the subtitle bar of every earlier episode.

  python3 render_video.py <video-folder> landscape|portrait|both [--from 36 --to 56 --out folder]
  python3 render_video.py <video-folder> look --out folder      one picture of the whole cast

landscape  1920x1080, Narron left and the guest right. YouTube.
portrait   1080x1920, a hard cut to whoever is speaking. TikTok, Reels, Shorts. The subtitle bar ends
           above the channel name and the description and grows upward.

lesson.json names the audio, the script, the cast with each person's `look`, and `cuts`. A cut replaces the
two-shot for the spoken lines it names, and both forms show the same people in it. people.js draws the parts
once in a headless browser (the npm packages of ../chalk); this file moves them at 30 frames a second. The mouth
follows the loudness of the recording and opens only for the cue's speaker.
"""

import argparse
import array
import json
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
if sys.platform == "darwin":   # pydeps holds the macOS build of Pillow; Linux installs its own
    sys.path.insert(0, str(HERE / "pydeps"))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

sys.path.insert(0, str(HERE.parents[1]))
import narron_paths as P  # noqa: E402

FPS = 30
INK = (42, 26, 31)
PAPER = (255, 250, 244)
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    # Linux: drawn with the same letter widths as Arial, so lines wrap at the same words
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
]
NARRON = {"hair": "short", "hairColor": "brown", "coat": "orange", "headphones": "orange"}
TABLE_Y = 400          # person space, see people.js
ELBOW = (172, 372)

# The subtitle bar. `bottom` is its lower edge; it grows upward. In portrait it ends at 1480, because the channel
# name and the description cover the bottom of the phone.
BARS = {
    "landscape": {"left": 105, "right": 1815, "bottom": 1053, "text": 144, "wrap": 1560, "top": 18, "gap": 42, "line": 63, "pad": 69, "font": 51, "name": 33, "radius": 27},
    "portrait": {"left": 64, "right": 972, "bottom": 1480, "text": 92, "wrap": 852, "top": 16, "gap": 40, "line": 54, "pad": 56, "font": 44, "name": 28, "radius": 18},
}
SIZES = {"landscape": (1920, 1080), "portrait": (1080, 1920)}
MICS = [{"kind": "mic", "x": 890, "dir": -1}, {"kind": "mic", "x": 1030, "dir": 1}, {"kind": "mug", "x": 150}]
# How many people are in the frame decides their size and place: left to right, scale, table height.
SPOTS = {
    ("landscape", 1): {"x": (960,), "scale": 1.28, "table": 790},
    ("landscape", 2): {"x": (440, 1480), "scale": 1.28, "table": 790},
    ("portrait", 1): {"x": (410, 670), "scale": 1.95, "table": 1290},     # who looks right stands left, and back
    ("portrait", 2): {"x": (235, 845), "scale": 0.96, "table": 1130},
}


def finished(lesson_dir: Path, lesson: dict, form: str) -> Path:
    """Where a full video goes: publish/ for an episode folder, else beside lesson.json."""
    hit = P.episode_of(lesson_dir.name)
    if hit and lesson_dir == P.video_dir(P.WORKSPACE, *hit):
        out = P.video_file(P.WORKSPACE, *hit, form)
    else:
        stem = Path(lesson.get("out", "episode.mp4"))
        out = lesson_dir / (stem.name if form == "long" else f"{stem.stem}.vertical{stem.suffix}")
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise SystemExit("No subtitle font. On Linux run: sh tools/ci/setup-env.sh system")


def wrap(draw, text, width, face):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=face) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def cue_at(cues, t):
    """Cue whose subtitle is on screen, matching the landscape hold-through-gap rule."""
    if not cues or t < cues[0]["start"]:
        return None, 0
    i = 0
    while i + 1 < len(cues) and t >= cues[i + 1]["start"]:
        i += 1
    return cues[i], i


def draw_subtitle(img, lines, speaker, color, box, origin, name_font, body_font, line_h, name_gap, radius=18):
    pen = ImageDraw.Draw(img)
    pen.rounded_rectangle(box, radius=radius, fill=INK)
    x, top = origin
    pen.text((x, top), speaker, font=name_font, fill=color)
    for i, line in enumerate(lines):
        pen.text((x, top + name_gap + i * line_h), line, font=body_font, fill=PAPER)


def probe_duration(audio):
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(audio)],
        check=True, capture_output=True, text=True,
    )
    return float(probe.stdout.strip())


def norm_text(text):
    return " ".join((text or "").split())


def spoken_lines(script_text):
    """Spoken lines of an episode txt: 1-based file line, speaker, words after the tag."""
    rows = []
    for i, raw in enumerate(script_text.splitlines(), start=1):
        line = raw.strip()
        if ":" not in line:
            continue
        speaker, rest = line.split(":", 1)
        rest = rest.strip()
        if rest.startswith("[") and "]" in rest:
            rest = rest.split("]", 1)[1].strip()
        if speaker and rest:
            rows.append({"line": i, "speaker": speaker.strip(), "text": rest})
    return rows


def cuts_for_cues(spoken, cues, cuts):
    """The cut that covers each cue, matched to script lines in order. None keeps the two-shot."""
    out = []
    j = 0
    warned = False
    for cue in cues:
        text = norm_text(cue.get("text", ""))
        if j < len(spoken) and norm_text(spoken[j]["text"]) != text and not warned:
            print(f"cue text does not follow the script, searching ahead: {text[:60]}", file=sys.stderr)
            warned = True
        while j < len(spoken) and norm_text(spoken[j]["text"]) != text:
            j += 1
        line_no = None
        if j < len(spoken):
            line_no = spoken[j]["line"]
            j += 1
        elif not warned:
            print(f"cue not in script: {text[:60]}", file=sys.stderr)
            warned = True
        hit = None
        if line_no is not None:
            for cut in cuts or []:
                if int(cut["start"]) <= line_no <= int(cut["end"]):
                    hit = cut
                    break
        out.append(hit)
    return out


def shot(form, cast, cut, speaker):
    """Who is in the frame: (room, [(name, dir, x)], spot). dir 1 looks right.

    No cut: both people, or in portrait only the speaker. A cut: `show` names one or two people; the first
    belongs at that desk or table and is on the right, whoever came to them is on the left.
    """
    pair = [p["name"] for p in cast if not p.get("cutaway")]
    if cut:
        show, room = cut["show"], cut["mark"]
        who = [(show[0], 1 if show[0] == pair[0] else -1)] if len(show) == 1 else [(show[1], 1), (show[0], -1)]
    elif form == "landscape":
        who, room = [(pair[0], 1), (pair[1], -1)], "talk"
    else:
        who, room = [(speaker, 1 if speaker == pair[0] else -1)], "talk"
    spot = SPOTS[form, len(who)]
    xs = spot["x"] if len(who) == len(spot["x"]) else (spot["x"][0 if who[0][1] > 0 else 1],)
    return room, [(name, d, x) for (name, d), x in zip(who, xs)], spot


def room_items(form, room):
    if room == "counter":
        return [{"kind": "counter", "x": 960 if form == "landscape" else 540}]
    if room == "talk" and form == "landscape":
        return MICS
    return [{"kind": "mug", "x": 150}] if room == "table" and form == "landscape" else []


def check_lesson(lesson, cues):
    """Say what is wrong before drawing anything."""
    names = [p["name"] for p in lesson["cast"]]
    bad = []
    if sum(not p.get("cutaway") for p in lesson["cast"]) != 2 or names[0] != "Narron":
        bad.append("cast needs Narron first, one guest, and `cutaway` on anyone else")
    bad += [f"{p['name']} has no look" for p in lesson["cast"] if p["name"] != "Narron" and not p.get("look")]
    bad += [f"cue speaker {s} is not in the cast" for s in sorted({c["speaker"] for c in cues} - set(names))]
    for cut in lesson.get("cuts") or []:
        if cut.get("mark") not in ("counter", "table") or not 1 <= len(cut.get("show", [])) <= 2 or set(cut["show"]) - set(names):
            bad.append(f"cut {cut}: mark is counter or table, show has one or two people of the cast")
    if bad:
        raise SystemExit("lesson.json: " + "; ".join(bad))


def loudness(audio, frames):
    """0..1 for every frame, against the loud parts of the whole recording."""
    rate = 6000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    pcm = array.array("h", raw[: len(raw) // 2 * 2])
    hop = rate // FPS
    rms = []
    for n in range(frames):
        part = pcm[n * hop:(n + 1) * hop]
        rms.append(math.sqrt(sum(v * v for v in part) / len(part)) if part else 0.0)
    top = sorted(rms)[int(len(rms) * 0.93)] or 1.0
    return [min(1.0, v / top) for v in rms]


def follow(values, up, down):
    out, cur = [], 0.0
    for v in values:
        cur += (v - cur) * (up if v > cur else down)
        out.append(cur)
    return out


def blink(t, seed):
    """1 = open, close to 0 = shut. One blink every three to five seconds."""
    at, i = 0.8 + seed, 0
    while at < t - 0.3:
        i += 1
        at += 3 + 2 * abs(math.sin(i * 12.9898 + seed * 78.233))
    d = abs(t - at)
    return 1.0 if d > 0.11 else 0.08 + 0.92 * (d / 0.11) ** 2


def tracks(cues, names, level, frames):
    """Per person and frame: mouth, energy (slow loudness), and how much this person has the floor."""
    out = {}
    for name in names:
        said = [0.0] * frames
        floor = [0.0] * frames
        for cue in cues:
            if cue["speaker"] != name:
                continue
            for n in range(int(cue["start"] * FPS), min(frames, int(cue["end"] * FPS) + 1)):
                said[n] = level[n]
                floor[n] = 1.0
        out[name] = {
            "mouth": follow(said, 0.75, 0.45),
            "energy": follow(follow(said, 0.12, 0.05), 0.2, 0.2),
            "floor": follow(follow(floor, 0.12, 0.09), 0.2, 0.2),
        }
    return out


class Person:
    def __init__(self, folder, key, origins, scale, side, at, seed):
        self.scale, self.dir, self.at, self.seed = scale, side, at, seed
        self.part = {p: (Image.open(folder / f"{key}.{p}.png").convert("RGBA"), origins[f"{key}.{p}"])
                     for p in ("body", "arm", "head", "eyes", "brows", "smile", "mouth")}
        im, (ox, oy) = self.part["body"]                       # anchored on the table, so breathing lifts the shoulders
        self.part["body"] = (im, (ox, oy + TABLE_Y * scale))
        im, (ox, oy) = self.part["head"]                       # smaller picture, quicker to turn
        box = im.getbbox()
        self.part["head"] = (im.crop(box), (ox - box[0], oy - box[1]))

    def stamp(self, img, part, x, y, turn=0.0, sy=1.0, pic=None):
        """Put a part with its origin at x, y. Works between pixels, so slow moves do not step."""
        im, (ox, oy) = self.part[part]
        im = pic or im
        reach = 0 if not turn else int(max(im.size) * 0.75) + 4
        pad = 3 + reach
        x0, y0 = math.floor(x - ox) - pad, math.floor(y - oy * sy) - pad
        w, h = im.width + 2 * pad, im.height + 2 * pad
        c, s = math.cos(turn), math.sin(turn)
        fx, fy = x - x0, y - y0
        moved = im.transform((w, h), Image.Transform.AFFINE,
                             (c, s, ox - c * fx - s * fy, -s / sy, c / sy, oy + (s * fx - c * fy) / sy),
                             Image.Resampling.BICUBIC)
        box = moved.getbbox()
        if box:
            moved = moved.crop(box)
            img.paste(moved, (x0 + box[0], y0 + box[1]), moved)

    def face(self, mouth, open_eyes, brow):
        head, (hx, hy) = self.part["head"]
        pic = head.copy()

        def put(name, cy, sy=1.0, dy=0.0):
            im, (ox, oy) = self.part[name]
            mid = cy * self.scale
            h = max(2, round(im.height * sy))
            if h != im.height:
                im = im.resize((im.width, h), Image.Resampling.BICUBIC)
            top = hy + mid - (mid + oy) * sy + dy
            pic.alpha_composite(im, (round(hx - ox), round(top)))
        put("eyes", 0, open_eyes)
        put("brows", -30, 1.0, -brow * self.scale)
        if mouth < 0.1:
            put("smile", 66)
        else:
            put("mouth", 62, 0.28 + 0.85 * mouth)
        return pic

    def draw(self, img, t, mouth, energy, floor):
        s, d, k = self.scale, self.dir, self.seed
        x, y = self.at
        breath = math.sin(t * 1.55 + k * 2)
        lean = d * floor * 7 * s + math.sin(t * 0.7 + k) * 2 * s
        nod = energy * (4.5 + 3.5 * math.sin(t * 5.1 + k)) * s
        listen = (1 - floor) * max(0.0, math.sin(t * 1.15 + k * 3)) ** 6 * 6 * s
        turn = math.radians(math.sin(t * 0.9 + k) * 1.5 + energy * math.sin(t * 2.7 + k) * 3.2 + d * floor * 1.6)
        self.stamp(img, "body", x + lean * 0.35, y + TABLE_Y * s, sy=1 + 0.008 * breath + 0.006 * floor)
        lift = floor * (0.42 + 0.35 * math.sin(t * 1.9 + k)) * min(1.0, energy * 2.2)
        self.stamp(img, "arm", x + lean * 0.35 + d * ELBOW[0] * s, y + ELBOW[1] * s, turn=-d * max(0.0, lift))
        pic = self.face(mouth, blink(t, k), 7 * energy + 2 * floor)
        self.stamp(img, "head", x + lean, y + nod + listen - breath * 1.6 * s, turn=turn, pic=pic)


_S = {}


def part_key(form, name, d, spot):
    return f"{form}.{name}.{'r' if d > 0 else 'l'}.{spot['scale']}"


def start(state):
    """One worker: load the pictures and fonts once."""
    _S.update(state)
    folder, form = Path(state["layers"]), state["form"]
    origins = json.loads((folder / "origins.json").read_text())
    order = [p["name"] for p in state["cast"]]
    _S["rooms"] = {r: Image.open(folder / f"{form}.{r}.room.png").convert("RGB") for r in state["rooms"]}
    _S["people"] = {key: Person(folder, key, origins, scale, d, None, 0.4 + 1.7 * order.index(name)) for key, name, d, scale in state["people"]}
    _S["fonts"] = font(BARS[form]["name"]), font(BARS[form]["font"])


def paint(n):
    """One finished frame."""
    t, form = n / FPS, _S["form"]
    cue, i = cue_at(_S["cues"], t)
    speaker = cue["speaker"] if cue else _S["cast"][0]["name"]
    room, who, spot = shot(form, _S["cast"], _S["cuts"][i] if cue else None, speaker)
    img = _S["rooms"][f"{room}{len(who)}"].copy()
    for name, d, x in who:
        tr, person = _S["tracks"][name], _S["people"][part_key(form, name, d, spot)]
        person.at = (x, spot["table"] - TABLE_Y * spot["scale"])
        person.draw(img, t, tr["mouth"][n], tr["energy"][n], tr["floor"][n])
    if cue:
        bar, lines = BARS[form], _S["wrapped"][i]
        top = bar["bottom"] - bar["pad"] - len(lines) * bar["line"]
        draw_subtitle(img, lines, speaker, tuple(_S["colors"][speaker]), (bar["left"], top, bar["right"], bar["bottom"]),
                      (bar["text"], top + bar["top"]), *_S["fonts"], bar["line"], bar["gap"], radius=bar["radius"])
    return img


def frame(n):
    return paint(n).tobytes()


def bake(folder, jobs):
    plan = Path(folder) / "plan.json"
    plan.write_text(json.dumps({"jobs": jobs}))
    if subprocess.run(["node", str(HERE / "layers.mjs"), str(plan), str(folder)]).returncode:
        raise SystemExit("The chalk pictures were not drawn; see the message above. First time: npm install in tools/render/chalk")


def look_of(person):
    return NARRON if person["name"] == "Narron" else person["look"]


def prepare(form, lesson, cues, cuts, level, frames, tmp):
    """Draw every part this form needs and return what a worker has to know."""
    cast = lesson["cast"]
    rooms, people = {}, {}
    for cue, cut in [({"speaker": cast[0]["name"]}, None), *zip(cues, cuts)]:
        room, who, spot = shot(form, cast, cut, cue["speaker"])
        rooms[f"{room}{len(who)}"] = [*SIZES[form], spot["table"], room_items(form, room)]
        for name, d, _ in who:
            people[part_key(form, name, d, spot)] = (name, d, spot["scale"])
    looks = {p["name"]: look_of(p) for p in cast}
    bake(tmp, [{"name": f"{form}.{r}", "room": args} for r, args in rooms.items()]
         + [{"name": k, "look": looks[n], "scale": s, "dir": d} for k, (n, d, s) in people.items()])
    bar, pen = BARS[form], ImageDraw.Draw(Image.new("RGB", (8, 8)))
    face = font(bar["font"])
    return {"form": form, "layers": str(tmp), "cast": cast, "cues": cues, "cuts": cuts, "rooms": list(rooms),
            "people": [(k, *v) for k, v in people.items()], "tracks": tracks(cues, list(looks), level, frames),
            "wrapped": [wrap(pen, c["text"], bar["wrap"], face) for c in cues], "colors": {p["name"]: p["color"] for p in cast}}


def render(form, lesson, cues, cuts, audio, level, n0, n1, out, workers):
    part = out.with_name(out.stem + ".part" + out.suffix)          # a stopped run leaves no half video under the real name
    with tempfile.TemporaryDirectory() as tmp:
        state = prepare(form, lesson, cues, cuts, level, len(level), tmp)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "{}x{}".format(*SIZES[form]), "-r", str(FPS), "-i", "-",
               "-ss", f"{n0 / FPS:.3f}", "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
               "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(part)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            with ProcessPoolExecutor(workers, initializer=start, initargs=(state,)) as pool:
                for a in range(n0, n1, 240):                  # in blocks, so finished frames do not pile up in memory
                    for data in pool.map(frame, range(a, min(n1, a + 240)), chunksize=6):
                        proc.stdin.write(data)
                    if (a - n0) % (240 * 10) == 0:
                        print(f"{form} {a / FPS:.0f}s / {n1 / FPS:.0f}s", flush=True)
        finally:
            proc.stdin.close()
            code = proc.wait()
    if code:
        raise SystemExit("ffmpeg failed")
    os.replace(part, out)
    print(out)


def cast_picture(lesson, out):
    """Everyone in the cast side by side, for a look before the full render."""
    cast, scale, step = lesson["cast"], 1.0, 460
    with tempfile.TemporaryDirectory() as tmp:
        w = step * len(cast)
        bake(tmp, [{"name": "cast", "room": [w, 700, 640, []]}]
             + [{"name": p["name"], "look": look_of(p), "scale": scale, "dir": 1 if i == 0 else -1} for i, p in enumerate(cast)])
        origins = json.loads((Path(tmp) / "origins.json").read_text())
        img = Image.open(Path(tmp) / "cast.room.png").convert("RGB")
        for i, p in enumerate(cast):
            d = 1 if i == 0 else -1
            Person(Path(tmp), p["name"], origins, scale, d, (step * i + step // 2 - d * 30, 640 - TABLE_Y * scale), 0.4 + i).draw(img, 2.0, 0.6 * (i % 2), 0.3 * (i % 2), i % 2)
    img.save(out)
    print(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("form", choices=["landscape", "portrait", "both", "look"])
    ap.add_argument("--from", dest="t0", type=float)
    ap.add_argument("--to", dest="t1", type=float)
    ap.add_argument("--audio", type=Path, help="another recording than the one lesson.json names")
    ap.add_argument("--out", type=Path, help="folder for a sample; the published files are not touched")
    ap.add_argument("--workers", type=int, default=min(6, os.cpu_count() or 1))
    a = ap.parse_args()
    folder = a.folder.resolve()
    lesson = json.loads((folder / "lesson.json").read_text())
    sample = a.t0 is not None or a.t1 is not None
    if (sample or a.form == "look") and not a.out:
        raise SystemExit("A sample or a look needs --out.")
    if a.out:
        a.out.mkdir(parents=True, exist_ok=True)
    if a.form == "look":
        check_lesson(lesson, [])
        return cast_picture(lesson, a.out / f"{folder.name}.look.png")
    cues = json.loads((folder / "cues.json").read_text())
    check_lesson(lesson, cues)
    cuts = [None] * len(cues)
    if lesson.get("cuts"):
        cuts = cuts_for_cues(spoken_lines((folder / lesson["script"]).resolve().read_text()), cues, lesson["cuts"])
    audio = a.audio or (folder / lesson["audio"]).resolve()
    if not audio.is_file():
        raise SystemExit(f"No recording: {audio}")
    total = math.ceil(probe_duration(audio) * FPS)
    n0, n1 = int((a.t0 or 0) * FPS), min(total, math.ceil(a.t1 * FPS) if a.t1 else total)
    if n0 >= n1:
        raise SystemExit("--from is after the end")
    level = loudness(audio, total)
    for form in ("landscape", "portrait") if a.form == "both" else (a.form,):
        out = a.out / f"{folder.name}.{form}{'.sample' if sample else ''}.mp4" if a.out else finished(folder, lesson, "long" if form == "landscape" else "short")
        render(form, lesson, cues, cuts, audio, level, n0, n1, out, a.workers)


if __name__ == "__main__":
    main()
