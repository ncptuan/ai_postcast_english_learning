#!/usr/bin/env python3
"""Render a two-speaker script to one mp3, with ElevenLabs (default) or a local Voicebox.

Script format — one turn per line:

    Narron: [warmly] Hey Kelvin, how was your first week?
    Kelvin: [tired] Oh man, it was hectic. [sigh] I am managing, slowly.

A line that is only [pause 3] puts 3 seconds of silence after the turn above it.

Speaker names must match keys in voices.json. The website Dialogue box is only
for auditioning a short scene. This script sends the whole episode.

Usage:
    cp .env.example .env          # put ELEVENLABS_API_KEY in .env
    cp voices.example.json voices.json
    python3 render_dialogue.py episodes/episode.example.txt

Local and free (open the Voicebox app first; voices are in voicebox_voices.json, for a lesson in lesson_voices.json):
    python3 render_dialogue.py episodes/episode.example.txt --engine voicebox
The same models without the app, on the CPU (Linux runner): --engine local
More silence before some lines (voicebox, local): --gaps '{"4": 0.76}'. Lines already read are not read again.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

import voicebox_engine

API = "https://api.elevenlabs.io/v1/text-to-dialogue"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import narron_paths as P  # noqa: E402
CHAR_LIMIT = 1800
PAUSE_LINE = re.compile(r"\[pause (\d+(?:\.\d+)?)\]", re.IGNORECASE)


def load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def parse_script(text: str, voices: dict[str, str]) -> list[tuple[str | None, str]]:
    """Return (speaker, words) turns. A pause is (None, seconds)."""
    turns: list[tuple[str | None, str]] = []
    speaker: str | None = None
    buf: list[str] = []

    def flush() -> None:
        if speaker is None:
            return
        line = " ".join(buf).strip()
        if line:
            turns.append((speaker, line))

    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        pause = PAUSE_LINE.fullmatch(line)
        if pause:
            if speaker is None and not turns:
                raise SystemExit("A pause cannot come before the first turn.")
            flush()
            speaker, buf = None, []
            turns.append((None, pause.group(1)))
            continue
        name, sep, rest = line.partition(":")
        if sep and name in voices:
            flush()
            speaker, buf = name, [rest.strip()]
        elif speaker is None:
            raise SystemExit(f"Line has no known speaker: {line}")
        else:
            buf.append(line)
    flush()
    if not turns:
        raise SystemExit("Script has no dialogue lines.")
    return turns


def chunk_turns(turns: list[tuple[str, str]], voices: dict[str, str]) -> list[list[dict[str, str]]]:
    batches: list[list[dict[str, str]]] = []
    batch: list[dict[str, str]] = []
    size = 0
    for speaker, text in turns:
        if len(text) > CHAR_LIMIT:
            raise SystemExit(f"{speaker} has a turn longer than {CHAR_LIMIT} characters. Split it.")
        if batch and size + len(text) > CHAR_LIMIT:
            batches.append(batch)
            batch, size = [], 0
        batch.append({"text": text, "voice_id": voices[speaker]})
        size += len(text)
    if batch:
        batches.append(batch)
    return batches


def split_at_pauses(turns: list[tuple[str | None, str]]) -> list[tuple[list[tuple[str, str]], float]]:
    """Group turns into (turns, seconds of silence after them)."""
    segments: list[tuple[list[tuple[str, str]], float]] = []
    current: list[tuple[str, str]] = []
    for speaker, text in turns:
        if speaker is None:
            if current:
                segments.append((current, float(text)))
                current = []
            else:
                before, seconds = segments[-1]
                segments[-1] = (before, seconds + float(text))
        else:
            current.append((speaker, text))
    if current:
        segments.append((current, 0.0))
    return segments


def render_batch(api_key: str, inputs: list[dict[str, str]], model_id: str, previous_request_id: str | None) -> tuple[bytes, str | None]:
    body: dict = {"inputs": inputs, "model_id": model_id}
    if previous_request_id:
        body["previous_request_ids"] = [previous_request_id]
    req = urllib.request.Request(
        API,
        data=json.dumps(body).encode(),
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            audio = resp.read()
            request_id = resp.headers.get("request-id")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"ElevenLabs {exc.code}: {detail}") from exc
    return audio, request_id


# ElevenLabs dialogue sits around -28 dB mean with peaks already near full
# scale. +6 dB doubles amplitude; the limiter keeps those rare peaks from clipping.
# atempo=0.9 is 10% slower and does not change pitch.
SPEECH_FILTER = "atempo=0.9,volume=6dB,alimiter=limit=0.95:attack=5:release=50:level=disabled"


def stitch(parts: list[Path], out: Path, pauses: list[float] | None = None) -> None:
    ffmpeg = shutil.which("ffmpeg")
    if pauses and any(pauses):
        if not ffmpeg:
            raise SystemExit("A script with [pause] needs ffmpeg on PATH.")
        inputs, chains = [], []
        for i, (part, seconds) in enumerate(zip(parts, pauses)):
            inputs += ["-i", str(part)]
            # Pad after atempo, so the silence keeps its written length.
            pad = f",apad=pad_dur={seconds}" if seconds else ""
            chains.append(f"[{i}:a]{SPEECH_FILTER}{pad},aresample=44100[a{i}]")
        joined = "".join(f"[a{i}]" for i in range(len(parts)))
        graph = ";".join(chains) + f";{joined}concat=n={len(parts)}:v=0:a=1[out]"
        subprocess.run(
            [ffmpeg, "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[out]",
             "-c:a", "libmp3lame", "-b:a", "128k", str(out)],
            check=True,
        )
        return
    if ffmpeg:
        listing = out.with_suffix(".txt")
        listing.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
        subprocess.run(
            [
                ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                "-af", SPEECH_FILTER, "-c:a", "libmp3lame", "-b:a", "128k", str(out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        listing.unlink(missing_ok=True)
        return
    out.write_bytes(b"".join(p.read_bytes() for p in parts))
    print("ffmpeg not found; parts were joined by appending mp3 bytes. Speech was not slowed.", file=sys.stderr)


def default_out(script: Path) -> Path:
    """The episode's audio file; a script that is not an episode goes to out/ beside this file."""
    hit = P.episode_of(script.stem)
    return P.audio(P.WORKSPACE, *hit) if hit else HERE / "out" / f"{script.stem}.mp3"


def side_of(script: Path) -> str:
    hit = P.episode_of(script.stem)
    return hit[1] if hit else "podcast"


def render_voicebox(args: argparse.Namespace) -> None:
    if args.voices != HERE / "voices.json":
        voices = json.loads(args.voices.read_text())
    else:
        voices = voicebox_engine.voices_of(HERE, side_of(args.script))
    turns = parse_script(args.script.read_text(), voices)
    out = args.out or default_out(args.script)
    if out.exists() and not args.force:
        raise SystemExit(f"{out} already exists. Use --force to replace it, or --out for another file.")
    out.parent.mkdir(parents=True, exist_ok=True)
    backend = None
    if args.engine == "local":
        from local_engine import LocalBackend
        backend = LocalBackend()
    voicebox_engine.render(turns, voices, out, args.tempo, backend, {int(n): float(s) for n, s in json.loads(args.gaps).items()})
    print(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a Narron/guest script to one mp3.")
    parser.add_argument("script", type=Path, help="Script file, one 'Name: line' per turn")
    parser.add_argument("--voices", type=Path, default=HERE / "voices.json")
    parser.add_argument("--out", type=Path, default=None, help="Output mp3 (default: out/<script name>.mp3)")
    parser.add_argument("--model", default="eleven_v4", help="ElevenLabs model")
    parser.add_argument("--engine", choices=["elevenlabs", "voicebox", "local"], default="elevenlabs")
    parser.add_argument("--tempo", type=float, default=None, help="voicebox, local: speech speed for this run, e.g. 0.85 (slower)")
    parser.add_argument("--force", action="store_true", help="voicebox, local: overwrite an existing mp3")
    parser.add_argument("--gaps", default="{}", help='voicebox, local: JSON, {"spoken line": more seconds of silence before it}')
    args = parser.parse_args()

    if args.engine != "elevenlabs":
        render_voicebox(args)
        return
    if args.gaps != "{}":
        raise SystemExit("--gaps works with --engine voicebox or local only.")

    if side_of(args.script) == "lesson" and args.voices == HERE / "voices.json":
        raise SystemExit("A lesson is read by Teacher, not in Narron's voice. Use --engine voicebox --tempo 0.85 (voices: lesson_voices.json).")

    load_env(HERE / ".env")
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set ELEVENLABS_API_KEY in working-space/tools/voice/.env")
    if not args.voices.exists():
        raise SystemExit(f"Missing {args.voices}. Copy voices.example.json to voices.json and paste voice IDs.")

    voices = json.loads(args.voices.read_text())
    missing = [name for name, voice_id in voices.items() if not str(voice_id).strip() or "PASTE_" in str(voice_id)]
    if missing:
        raise SystemExit(f"Paste real voice IDs for: {', '.join(missing)}")

    turns = parse_script(args.script.read_text(), voices)
    batches: list[list[dict[str, str]]] = []
    silence: list[float] = []
    for segment, seconds in split_at_pauses(turns):
        chunks = chunk_turns(segment, voices)
        batches += chunks
        silence += [0.0] * (len(chunks) - 1) + [seconds]
    out = args.out or default_out(args.script)
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)
    out.parent.mkdir(parents=True, exist_ok=True)

    parts: list[Path] = []
    previous_request_id: str | None = None
    for index, inputs in enumerate(batches, 1):
        audio, previous_request_id = render_batch(api_key, inputs, args.model, previous_request_id)
        part = part_dir / f"part_{index:02d}.mp3"
        part.write_bytes(audio)
        parts.append(part)
        print(f"{part.name}: {len(inputs)} turns, {sum(len(item['text']) for item in inputs)} chars")

    stitch(parts, out, silence)
    print(out)


if __name__ == "__main__":
    main()
