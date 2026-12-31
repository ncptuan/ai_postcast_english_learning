"""Render a script with a local Voicebox server: one generation per turn, joined by ffmpeg.

Used by render_dialogue.py --engine voicebox. Speaker settings are in voicebox_voices.json:
    {"profile": "Narron", "engine": "chatterbox_turbo"}  a cloned voice saved in Voicebox
    {"kokoro": "af_heart"}                               a Kokoro preset voice
"tempo" is optional (ffmpeg atempo, default 0.9).
A chalkboard lesson has one speaker, Teacher, in lesson_voices.json. Podcasts never read that file.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "http://127.0.0.1:17493"
PAUSE_SECONDS = 0.35
DEFAULT_TEMPO = 0.9
# Tags Chatterbox Turbo performs. Every other [tag] is removed before sending.
CHATTERBOX_TAGS = {
    "laugh", "chuckle", "gasp", "cough", "sigh", "groan", "sniff", "shush", "clear throat",
    "angry", "crying", "dramatic", "fear", "happy", "narration", "sarcastic", "surprised",
    "whispering", "advertisement",
}


def voices_of(folder: Path, side: str) -> dict[str, dict]:
    """Speaker settings for one side of an ID. The two casts are apart, so a lesson cannot be read in Narron's voice."""
    name = "lesson_voices.json" if side == "lesson" else "voicebox_voices.json"
    return json.loads((folder / name).read_text(encoding="utf-8"))


def call(path: str, body: dict | None = None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as res:
            payload = res.read()
            return payload if res.headers.get_content_type().startswith("audio/") else json.loads(payload)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Voicebox {exc.code} {path}: {exc.read().decode('utf-8', 'replace')}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Cannot reach Voicebox at {BASE}. Open the Voicebox app first.") from exc


def clean_text(text: str, engine: str) -> str:
    def keep(match: re.Match) -> str:
        tag = match.group(1).strip().lower()
        return f"[{tag}]" if engine == "chatterbox_turbo" and tag in CHATTERBOX_TAGS else ""

    return " ".join(re.sub(r"\[([^\]]*)\]", keep, text).split())


def resolve(name: str, spec: dict, profiles: dict[str, str]) -> tuple[str, str]:
    """Return (profile_id, engine), creating a Kokoro preset profile when missing."""
    if "kokoro" in spec:
        label = f"kokoro_{spec['kokoro']}"
        if label not in profiles:
            profiles[label] = call("/profiles", {
                "name": label, "language": "en", "voice_type": "preset", "preset_engine": "kokoro",
                "preset_voice_id": spec["kokoro"], "default_engine": "kokoro",
            })["id"]
        return profiles[label], "kokoro"
    if spec["profile"] not in profiles:
        raise SystemExit(
            f"{name}: Voicebox has no voice named '{spec['profile']}'. "
            "Import profile-narron.voicebox.zip with Import Voice."
        )
    return profiles[spec["profile"]], spec["engine"]


def generate(profile_id: str, engine: str, text: str, out: Path) -> None:
    job = call("/generate", {"profile_id": profile_id, "engine": engine, "text": text})
    deadline = time.time() + 900
    while time.time() < deadline:
        row = call(f"/history/{job['id']}")
        if row["status"] == "completed":
            partial = out.with_suffix(".partial")
            partial.write_bytes(call(f"/audio/{job['id']}"))
            partial.replace(out)
            return
        if row["status"] == "failed":
            raise SystemExit(f"Voicebox failed on: {text}\n{row['error']}")
        time.sleep(2)
    raise SystemExit(f"Voicebox did not finish within 15 minutes: {text}")


def stitch(parts: list[tuple[Path, float, float]], out: Path) -> None:
    """Level each part on its own, then join them.

    One ffmpeg holding every part needs over 2 GB for a podcast, which killed a 7 GB runner
    that still had the voice models in memory.
    """
    with tempfile.TemporaryDirectory() as tmp:
        def level(job: tuple[int, tuple[Path, float, float]]) -> Path:
            i, (path, tempo, pause) = job
            done = Path(tmp) / f"{i:04d}.wav"
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(path), "-af",
                 f"atempo={tempo},loudnorm=I=-18:TP=-1.5:LRA=11,"
                 f"aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={pause}",
                 "-c:a", "pcm_f32le", str(done)],
                check=True,
            )
            return done

        with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
            levelled = list(pool.map(level, enumerate(parts)))
        listing = Path(tmp) / "parts.txt"
        listing.write_text("".join(f"file '{p.name}'\n" for p in levelled))
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
             "-c:a", "libmp3lame", "-b:a", "128k", str(out)],
            check=True,
        )


def render(turns: list[tuple[str | None, str]], voices: dict[str, dict], out: Path, tempo_override: float | None = None,
           backend=None, gaps: dict[int, float] | None = None) -> None:
    """`backend` replaces the Voicebox app (see local_engine.py). `gaps`: {spoken line, from 1: more seconds of silence before it}."""
    if not shutil.which("ffmpeg"):
        raise SystemExit("The voicebox engine needs ffmpeg on PATH.")
    profiles = {} if backend else {p["name"]: p["id"] for p in call("/profiles")}
    part_dir = out.parent / f"{out.stem}-{backend.parts_suffix if backend else 'voicebox-parts'}"
    part_dir.mkdir(parents=True, exist_ok=True)

    parts: list[tuple[Path, float, float]] = []
    total = sum(1 for speaker, _ in turns if speaker is not None)
    index, gaps = 0, dict(gaps or {})
    if wrong := [n for n in gaps if not 1 < n <= total]:
        raise SystemExit(f"No silence can go before line {wrong}: the script has {total} spoken lines.")
    for speaker, raw in turns:
        if speaker is None:
            # A written pause replaces the short gap after the turn above it.
            path, tempo, pause = parts[-1]
            parts[-1] = (path, tempo, float(raw) + (0 if pause == PAUSE_SECONDS else pause))
            continue
        index += 1
        if index in gaps:
            path, tempo, pause = parts[-1]
            parts[-1] = (path, tempo, pause + gaps[index])
        spec = voices[speaker]
        profile_id, engine = backend.resolve(speaker, spec) if backend else resolve(speaker, spec, profiles)
        text = clean_text(raw, engine)
        if not text:
            continue
        # The name carries a hash of voice and words, so a rerun only redoes what changed.
        how = backend.reading(engine, text) if hasattr(backend, "reading") else ""
        key = hashlib.sha1(f"{profile_id}|{engine}|{text}{how}".encode()).hexdigest()[:10]
        part = part_dir / f"{index:03d}_{speaker}_{key}.wav"
        state = "cached"
        if not part.exists():
            started = time.time()
            (backend.generate if backend else generate)(profile_id, engine, text, part)
            state = f"{time.time() - started:.0f}s"
        print(f"{index}/{total} {speaker}: {state}", flush=True)
        parts.append((part, tempo_override or float(spec.get("tempo", DEFAULT_TEMPO)), PAUSE_SECONDS))
    stitch(parts, out)
    if backend:   # stage 2 keeps this folder between runs: a line that was rewritten must not leave its old reading there
        for old in set(part_dir.glob("*.wav")) - {part for part, _, _ in parts}:
            old.unlink()
