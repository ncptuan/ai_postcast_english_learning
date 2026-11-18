"""A 10-second 2D test cartoon. Renders straight into hello_10s.mp4 with ffmpeg."""

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SECONDS = 1280, 720, 24, 10
FRAMES = FPS * SECONDS
OUT = Path(__file__).with_name("hello_10s.mp4")

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT = font(42)
FONT_SM = font(28)
INK = (48, 36, 32)


def lerp(a, b, t):
    return a + (b - a) * max(0.0, min(1.0, t))


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def span(frame, a, b):
    return ease((frame - a) / (b - a)) if b != a else 1.0


def sky(img):
    grad = Image.new("RGB", (1, H))
    px = grad.load()
    for y in range(H):
        t = y / (H - 1)
        px[0, y] = (int(lerp(126, 255, t)), int(lerp(196, 214, t)), int(lerp(232, 156, t)))
    img.paste(grad.resize((W, H)))


def ellipse(draw, box, fill, outline=INK, width=4):
    draw.ellipse(box, fill=fill, outline=outline, width=width)


def bubble(draw, text, x, y, anchor="left"):
    box = draw.textbbox((0, 0), text, font=FONT)
    tw, th = box[2] - box[0], box[3] - box[1]
    pad_x, pad_y = 22, 14
    bw, bh = tw + pad_x * 2, th + pad_y * 2
    left = x if anchor == "left" else x - bw
    top = y - bh
    draw.rounded_rectangle((left, top, left + bw, top + bh), radius=22, fill=(255, 252, 245), outline=INK, width=4)
    tail = [(x + 18, top + bh - 2), (x + 36, top + bh + 18), (x + 48, top + bh - 2)]
    if anchor == "right":
        tail = [(left + bw - 48, top + bh - 2), (left + bw - 30, top + bh + 18), (left + bw - 16, top + bh - 2)]
    draw.polygon(tail, fill=(255, 252, 245))
    draw.line(tail + [tail[0]], fill=INK, width=4)
    draw.text((left + pad_x, top + pad_y - 4), text, font=FONT, fill=INK)


def person(draw, x, feet, body, face, phase, walking, waving, blink):
    bob = math.sin(phase) * (7 if walking else 2)
    y = feet + bob
    leg = math.sin(phase) * (16 if walking else 2)
    # shoes land near y - 72; the shadow belongs there, not at the anchor
    shoe = y - 68
    draw.ellipse((x - 34, shoe - 2, x + 34, shoe + 14), fill=(70, 120, 58))
    # legs
    for side in (-1, 1):
        lx = x + side * 16
        ly = y - 78 + (leg if side > 0 else -leg)
        draw.line((x + side * 8, y - 92, lx, ly), fill=INK, width=10)
        draw.ellipse((lx - 12, ly - 6, lx + 14, ly + 10), fill=body, outline=INK, width=3)
    # body
    ellipse(draw, (x - 42, y - 168, x + 42, y - 78), body)
    # arm back
    draw.line((x - 30, y - 140, x - 58, y - 108), fill=INK, width=9)
    ellipse(draw, (x - 70, y - 118, x - 48, y - 96), face)
    # arm front
    if waving:
        draw.line((x + 28, y - 142, x + 58, y - 176), fill=INK, width=9)
        ellipse(draw, (x + 46, y - 194, x + 72, y - 168), face)
    else:
        swing = math.sin(phase + 1.2) * (14 if walking else 0)
        draw.line((x + 28, y - 140, x + 54, y - 104 + swing), fill=INK, width=9)
        ellipse(draw, (x + 42, y - 114 + swing, x + 66, y - 92 + swing), face)
    # head
    ellipse(draw, (x - 40, y - 236, x + 40, y - 156), face)
    # hair cap
    draw.pieslice((x - 40, y - 244, x + 40, y - 176), 200, 340, fill=body, outline=INK, width=4)
    # eyes
    if blink:
        draw.arc((x - 22, y - 214, x - 8, y - 202), 200, 340, fill=INK, width=3)
        draw.arc((x + 8, y - 214, x + 22, y - 202), 200, 340, fill=INK, width=3)
    else:
        ellipse(draw, (x - 22, y - 216, x - 8, y - 200), (255, 255, 255), width=2)
        ellipse(draw, (x + 8, y - 216, x + 22, y - 200), (255, 255, 255), width=2)
        ellipse(draw, (x - 18, y - 212, x - 12, y - 204), INK, width=1)
        ellipse(draw, (x + 12, y - 212, x + 18, y - 204), INK, width=1)
    # smile
    draw.arc((x - 16, y - 198, x + 16, y - 176), 20, 160, fill=INK, width=3)


def frame_image(n):
    img = Image.new("RGB", (W, H))
    sky(img)
    d = ImageDraw.Draw(img)

    # sun
    pulse = 6 * math.sin(n / 12)
    sx, sy = 180, 130
    ellipse(d, (sx - 58 - pulse, sy - 58 - pulse, sx + 58 + pulse, sy + 58 + pulse), (255, 214, 80), outline=None, width=0)
    for i in range(8):
        ang = n / 30 + i * math.tau / 8
        x1 = sx + math.cos(ang) * 74
        y1 = sy + math.sin(ang) * 74
        x2 = sx + math.cos(ang) * 98
        y2 = sy + math.sin(ang) * 98
        d.line((x1, y1, x2, y2), fill=(255, 196, 60), width=6)

    # clouds
    for base, speed, yy, sc in ((200, 0.35, 90, 1.0), (760, 0.22, 150, 0.75), (1080, 0.28, 70, 0.55)):
        cx = (base + n * speed) % (W + 280) - 140
        for ox, oy, rw, rh in ((0, 0, 70, 36), (-46, 10, 48, 28), (48, 12, 54, 30)):
            ellipse(d, (cx + ox * sc - rw * sc, yy + oy * sc - rh * sc, cx + ox * sc + rw * sc, yy + oy * sc + rh * sc), (255, 255, 255), outline=None, width=0)

    # hills and ground
    d.ellipse((-200, 470, 620, 860), fill=(118, 186, 86))
    d.ellipse((420, 500, 1500, 920), fill=(96, 168, 74))
    d.rectangle((0, 620, W, H), fill=(78, 150, 62))

    # tree
    d.rounded_rectangle((1040, 390, 1068, 560), radius=8, fill=(122, 78, 48), outline=INK, width=3)
    ellipse(d, (980, 300, 1130, 450), (62, 150, 72))
    ellipse(d, (940, 340, 1060, 470), (78, 168, 80))

    t = n / FPS
    narron_x = lerp(-80, 430, span(n, 0, 70))
    learner_x = lerp(1400, 860, span(n, 90, 155))
    narron_walk = n < 70
    learner_walk = 90 <= n < 155
    narron_wave = 70 <= n < 120 or n >= 200
    learner_wave = 155 <= n < 200 or n >= 210
    blink = (n % 96) < 4

    person(d, learner_x, 620, (64, 176, 168), (255, 236, 214), t * 8, learner_walk, learner_wave, blink)
    person(d, narron_x, 620, (255, 122, 89), (255, 228, 196), t * 8 + 0.6, narron_walk, narron_wave, blink and n > 8)

    if 72 <= n < 128:
        bubble(d, "Hello!", narron_x - 10, 300)
    elif 156 <= n < 206:
        bubble(d, "Hi!", learner_x + 10, 300, anchor="right")
    elif n >= 206:
        bubble(d, "Nice to meet you.", 470, 250)

    d.rounded_rectangle((36, 28, 430, 84), radius=16, fill=(255, 252, 245), outline=INK, width=3)
    d.text((54, 40), "10-second animation test", font=FONT_SM, fill=INK)
    return img


def main():
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart",
        str(OUT),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(FRAMES):
        proc.stdin.write(frame_image(n).tobytes())
        if n % 48 == 0:
            print(f"frame {n}/{FRAMES}", flush=True)
    proc.stdin.close()
    code = proc.wait()
    if code != 0:
        sys.exit(code)
    print(OUT)


if __name__ == "__main__":
    main()
