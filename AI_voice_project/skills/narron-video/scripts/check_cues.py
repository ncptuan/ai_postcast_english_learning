#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Flag episode cue timings that would put the wrong subtitle on screen.

A cue is one script line with start and end in seconds. Teaching lines that
repeat the previous line's sentences get aligned onto that previous line and
shrink to a fraction of a second. Stdout is one JSON object. Exit 0 when every
cue is usable, 1 when any cue is flagged, 2 on usage or a missing file.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def flags_for(cues: list[dict]) -> list[dict]:
    found: list[dict] = []
    previous_start = -1.0
    for index, cue in enumerate(cues, 1):
        words = max(1, len(str(cue.get("text", "")).split()))
        start = float(cue["start"])
        end = float(cue["end"])
        span = end - start
        rate = span / words
        reasons: list[str] = []
        if span <= 0:
            reasons.append("end is not after start")
        if start < previous_start:
            reasons.append("starts before the previous line")
        if words >= 10 and rate < 0.15:
            reasons.append("too short for the words")
        if words >= 10 and rate > 0.65:
            reasons.append("too long for the words")
        if reasons:
            found.append({
                "line": index,
                "speaker": cue.get("speaker", ""),
                "start": round(start, 3),
                "end": round(end, 3),
                "words": words,
                "seconds_per_word": round(rate, 3),
                "reasons": reasons,
                "text": str(cue.get("text", ""))[:80],
            })
        previous_start = start
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Flag cue timings that would desync subtitles.")
    parser.add_argument("cues", type=Path, help="cues.json from align_cues.py")
    args = parser.parse_args()
    if not args.cues.is_file():
        print(json.dumps({"ok": False, "error": f"missing {args.cues}"}))
        return 2
    cues = json.loads(args.cues.read_text())
    found = flags_for(cues)
    json.dump({"ok": not found, "lines": len(cues), "flags": found}, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
