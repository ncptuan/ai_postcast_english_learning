"""Paint a lesson video from cues.json and the sprites render_episode.mjs just wrote.

The room, the subtitle bar, and the mouth flap are the same for every lesson.
"""

import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo" / "pydeps"))
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
INK = (42, 26, 31)
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial Bold.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT = font(34)
FONT_NAME = font(22)


def wrap(draw, text, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=FONT) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def load_sprites(lesson_dir, cast):
    sprites = {}
    for person in cast:
        key = person["name"]
        for pose in ("rest", "talk"):
            im = Image.open(lesson_dir / "sprites" / f"{key.lower()}_{pose}.png").convert("RGBA")
            im = im.crop(im.getbbox())
            scale = 470 / im.height
            sprites[(key, pose)] = im.resize((max(1, int(im.width * scale)), 470), Image.Resampling.LANCZOS)
    return sprites


def main():
    lesson_dir = Path(sys.argv[1]).resolve()
    lesson = json.loads((lesson_dir / "lesson.json").read_text())
    cues = json.loads((lesson_dir / "cues.json").read_text())
    audio = (lesson_dir / lesson["audio"]).resolve()
    out = lesson_dir / lesson.get("out", "episode.mp4")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(audio)],
        check=True, capture_output=True, text=True,
    )
    duration = float(probe.stdout.strip())
    frames = math.ceil(duration * FPS)
    measure = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    wrapped = [wrap(measure, cue["text"], 1040) for cue in cues]
    colors = {person["name"]: tuple(person["color"]) for person in lesson["cast"]}
    places = [(person["name"], person["x"]) for person in lesson["cast"]]
    sprites = load_sprites(lesson_dir, lesson["cast"])

    base = Image.new("RGB", (W, H), (243, 236, 223))
    draw = ImageDraw.Draw(base)
    draw.rectangle((0, 500, W, H), fill=(214, 196, 174))
    draw.rectangle((0, 492, W, 508), fill=(186, 166, 144))
    draw.polygon([(0, 0), (220, 0), (0, 500)], fill=(232, 222, 206))

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(audio),
        "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", "-shortest",
        str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cue_i = 0
    for n in range(frames):
        t = n / FPS
        while cue_i + 1 < len(cues) and t >= cues[cue_i + 1]["start"]:
            cue_i += 1
        current = cues[cue_i] if cues and t >= cues[0]["start"] else None
        talking = bool(current and current["start"] <= t <= current["end"])
        flap = (n % 4) != 3
        img = base.copy()
        for name, x in places:
            active = talking and current["speaker"] == name
            sprite = sprites[(name, "talk" if active and flap else "rest")]
            bob = math.sin(n / 10 + (0 if name == places[0][0] else 1.3)) * (5 if active else 2)
            img.paste(sprite, (x - sprite.width // 2, 512 - sprite.height + int(bob)), sprite)
        if current:
            lines = wrapped[cue_i]
            block_h = 36 + len(lines) * 42
            top = H - block_h - 28
            pen = ImageDraw.Draw(img)
            pen.rounded_rectangle((70, top, W - 70, H - 18), radius=18, fill=INK)
            pen.text((96, top + 12), current["speaker"], font=FONT_NAME, fill=colors[current["speaker"]])
            for i, line in enumerate(lines):
                pen.text((96, top + 40 + i * 42), line, font=FONT, fill=(255, 250, 244))
        proc.stdin.write(img.tobytes())
        if n % (FPS * 30) == 0:
            print(f"{t:.0f}s / {duration:.0f}s", flush=True)
    proc.stdin.close()
    code = proc.wait()
    if code != 0:
        sys.exit(code)
    print(out)


if __name__ == "__main__":
    main()
