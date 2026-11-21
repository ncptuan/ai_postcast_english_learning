"""Paint a lesson video from cues.json and the sprites render_episode.mjs just wrote.

The room, the subtitle bar, and the mouth flap are the same for every lesson.

landscape (default): 1920x1080, both people in one frame. YouTube.
                     lesson.json x is still on a 1280-wide layout; it is scaled up.
portrait:            1080x1920, hard cut to whoever is speaking. TikTok, Reels, Shorts.
                     Subtitle text and timing stay on the same cues. The bar
                     ends above the channel name and the description, and grows
                     upward. The shot changes when the cue's speaker changes.

Usage:
  python3 render_video.py <lesson-folder> [landscape|portrait|both|portrait-stills|portrait-sample]
"""

import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo" / "pydeps"))
from PIL import Image, ImageDraw, ImageFont

# Output is Full HD. Cast x and the room are authored on a 1280x720 layout.
DESIGN_W = 1280
W, H, FPS = 1920, 1080, 24
LAND_SCALE = W / DESIGN_W
INK = (42, 26, 31)
WALL = (243, 236, 223)
FLOOR = (214, 196, 174)
BASEBOARD = (186, 166, 144)
WEDGE = (232, 222, 206)
PAPER = (255, 250, 244)
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial Bold.ttf",
]

# 9:16. The channel name and the description cover the bottom of the phone
# on TikTok, Reels, and Shorts. The burned subtitle ends at P_SUB_BOTTOM and
# grows upward, so a short line stays by the feet and off the mouth.
# 1480 clears that band on a posted 1080x1920 frame. The speaker stays put.
PW, PH = 1080, 1920
P_FLOOR = 1340
P_CHAR_H = 1120
P_FEET = P_FLOOR + 16
P_MARGIN_L = 64
P_MARGIN_R = 108
P_SUB_BOTTOM = 1480
P_PAD_X = 28


def px(n):
    return int(round(n * LAND_SCALE))


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT = font(px(34))
FONT_NAME = font(px(22))
P_FONT = font(44)
P_FONT_NAME = font(28)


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


def load_sprites(lesson_dir, cast, height):
    sprites = {}
    for person in cast:
        key = person["name"]
        for pose in ("rest", "talk"):
            im = Image.open(lesson_dir / "sprites" / f"{key.lower()}_{pose}.png").convert("RGBA")
            im = im.crop(im.getbbox())
            scale = height / im.height
            sprites[(key, pose)] = im.resize(
                (max(1, int(im.width * scale)), height), Image.Resampling.LANCZOS
            )
    return sprites


def cue_at(cues, t):
    """Cue whose subtitle is on screen, matching the landscape hold-through-gap rule."""
    if not cues or t < cues[0]["start"]:
        return None, 0
    i = 0
    while i + 1 < len(cues) and t >= cues[i + 1]["start"]:
        i += 1
    return cues[i], i


def open_ffmpeg(width, height, audio, out, audio_ss=0.0):
    cmd = ["ffmpeg", "-y", "-v", "error"]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}", "-r", str(FPS), "-i", "-"]
    if audio_ss:
        cmd += ["-ss", f"{audio_ss:.3f}"]
    cmd += [
        "-i", str(audio),
        "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", "-shortest",
        str(out),
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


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


def load_lesson(lesson_dir):
    lesson = json.loads((lesson_dir / "lesson.json").read_text())
    cues = json.loads((lesson_dir / "cues.json").read_text())
    audio = (lesson_dir / lesson["audio"]).resolve()
    colors = {person["name"]: tuple(person["color"]) for person in lesson["cast"]}
    return lesson, cues, audio, colors


def render_landscape(lesson_dir, lesson, cues, audio, colors):
    out = lesson_dir / lesson.get("out", "episode.mp4")
    duration = probe_duration(audio)
    frames = math.ceil(duration * FPS)
    measure = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    wrapped = [wrap(measure, cue["text"], px(1040), FONT) for cue in cues]
    places = [(person["name"], px(person["x"])) for person in lesson["cast"]]
    sprites = load_sprites(lesson_dir, lesson["cast"], px(470))
    feet = px(512)

    base = Image.new("RGB", (W, H), WALL)
    draw = ImageDraw.Draw(base)
    draw.rectangle((0, px(500), W, H), fill=FLOOR)
    draw.rectangle((0, px(492), W, px(508)), fill=BASEBOARD)
    draw.polygon([(0, 0), (px(220), 0), (0, px(500))], fill=WEDGE)

    proc = open_ffmpeg(W, H, audio, out)
    try:
        for n in range(frames):
            t = n / FPS
            current, cue_i = cue_at(cues, t)
            talking = bool(current and current["start"] <= t <= current["end"])
            flap = (n % 4) != 3
            img = base.copy()
            for name, x in places:
                active = talking and current["speaker"] == name
                sprite = sprites[(name, "talk" if active and flap else "rest")]
                bob = math.sin(n / 10 + (0 if name == places[0][0] else 1.3)) * (px(5) if active else px(2))
                img.paste(sprite, (x - sprite.width // 2, feet - sprite.height + int(bob)), sprite)
            if current:
                lines = wrapped[cue_i]
                block_h = px(36) + len(lines) * px(42)
                top = H - block_h - px(28)
                draw_subtitle(
                    img, lines, current["speaker"], colors[current["speaker"]],
                    (px(70), top, W - px(70), H - px(18)), (px(96), top + px(12)),
                    FONT_NAME, FONT, px(42), px(28), radius=px(18),
                )
            proc.stdin.write(img.tobytes())
            if n % (FPS * 30) == 0:
                print(f"landscape {t:.0f}s / {duration:.0f}s", flush=True)
    finally:
        proc.stdin.close()
    code = proc.wait()
    if code != 0:
        sys.exit(code)
    print(out)


def portrait_shots(lesson_dir, cast):
    """One room and one standing spot per person. They face the partner who is off screen."""
    sprites = load_sprites(lesson_dir, cast, P_CHAR_H)
    shots = {}
    for person in cast:
        name = person["name"]
        looks_right = person.get("dir", 1) >= 0
        room = Image.new("RGB", (PW, PH), WALL)
        draw = ImageDraw.Draw(room)
        draw.rectangle((0, P_FLOOR, PW, PH), fill=FLOOR)
        draw.rectangle((0, P_FLOOR - 10, PW, P_FLOOR + 10), fill=BASEBOARD)
        if looks_right:
            draw.polygon([(0, 0), (300, 0), (0, P_FLOOR)], fill=WEDGE)
            cx = int(PW * 0.44)
        else:
            draw.polygon([(PW, 0), (PW - 300, 0), (PW, P_FLOOR)], fill=WEDGE)
            cx = int(PW * 0.56)
        shots[name] = {"room": room, "x": cx, "phase": 0 if looks_right else 1.3}
    return sprites, shots


def paint_portrait(sprites, shots, name, active, flap, n, lines, colors, cue):
    shot = shots[name]
    sprite = sprites[(name, "talk" if active and flap else "rest")]
    bob = math.sin(n / 10 + shot["phase"]) * (6 if active else 2)
    img = shot["room"].copy()
    img.paste(sprite, (shot["x"] - sprite.width // 2, P_FEET - sprite.height + int(bob)), sprite)
    if cue:
        block_h = 20 + 36 + len(lines) * 54
        top = P_SUB_BOTTOM - block_h
        draw_subtitle(
            img, lines, cue["speaker"], colors[cue["speaker"]],
            (P_MARGIN_L, top, PW - P_MARGIN_R, P_SUB_BOTTOM),
            (P_MARGIN_L + P_PAD_X, top + 16),
            P_FONT_NAME, P_FONT, 54, 40,
        )
    return img


def speaker_on_screen(cues, cast, t):
    """Who the camera is on. Holds the last speaker through the gap, then cuts at the next cue."""
    current, cue_i = cue_at(cues, t)
    if current:
        return current["speaker"], current, cue_i
    return cast[0]["name"], None, 0


def render_portrait(lesson_dir, lesson, cues, audio, colors, t0=None, t1=None, stills=None):
    duration = probe_duration(audio)
    end = duration if t1 is None else min(t1, duration)
    start = 0.0 if t0 is None else t0
    measure = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    text_w = PW - P_MARGIN_L - P_MARGIN_R - 2 * P_PAD_X
    wrapped = [wrap(measure, cue["text"], text_w, P_FONT) for cue in cues]
    sprites, shots = portrait_shots(lesson_dir, lesson["cast"])

    def frame(n):
        t = n / FPS
        name, current, cue_i = speaker_on_screen(cues, lesson["cast"], t)
        talking = bool(current and current["start"] <= t <= current["end"] and current["speaker"] == name)
        lines = wrapped[cue_i] if current else []
        return paint_portrait(
            sprites, shots, name, talking, (n % 4) != 3, n, lines, colors, current
        )

    if stills is not None:
        stills.mkdir(parents=True, exist_ok=True)
        for t in (2.0, 8.0, 31.6, 33.7, 36.2, 22.0):
            img = frame(int(t * FPS))
            dest = stills / f"t_{t:.1f}.png"
            img.save(dest)
            print(dest)
        return

    stem = Path(lesson.get("out", "episode.mp4"))
    suffix = "" if t0 is None else ".sample"
    out = lesson_dir / f"{stem.stem}.vertical{suffix}{stem.suffix}"
    n0 = int(start * FPS)
    n1 = math.ceil(end * FPS)
    proc = open_ffmpeg(PW, PH, audio, out, audio_ss=start)
    try:
        for n in range(n0, n1):
            proc.stdin.write(frame(n).tobytes())
            if (n - n0) % (FPS * 30) == 0:
                print(f"portrait {n / FPS:.0f}s / {end:.0f}s", flush=True)
    finally:
        proc.stdin.close()
    code = proc.wait()
    if code != 0:
        sys.exit(code)
    print(out)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 render_video.py <lesson-folder> [landscape|portrait|both|portrait-stills|portrait-sample]")
        sys.exit(1)
    lesson_dir = Path(sys.argv[1]).resolve()
    mode = sys.argv[2] if len(sys.argv) > 2 else "landscape"
    lesson, cues, audio, colors = load_lesson(lesson_dir)
    if mode in ("landscape", "both"):
        render_landscape(lesson_dir, lesson, cues, audio, colors)
    if mode in ("portrait", "both"):
        render_portrait(lesson_dir, lesson, cues, audio, colors)
    elif mode == "portrait-stills":
        render_portrait(
            lesson_dir, lesson, cues, audio, colors,
            stills=lesson_dir / "preview_vertical",
        )
    elif mode == "portrait-sample":
        render_portrait(lesson_dir, lesson, cues, audio, colors, t0=28.0, t1=48.0)
    elif mode != "landscape":
        print(f"Unknown mode: {mode}")
        sys.exit(1)


if __name__ == "__main__":
    main()
