#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Count spoken words in a Narron episode file.

Strips a leading speaker name and square-bracket tags, then counts the words
a listener would hear. Stdout is one JSON object. Diagnostics go to stderr.
Exit 0 on success, 2 on usage or a missing file.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SPEAKER = re.compile(r"^[A-Za-z][A-Za-z .'-]*:\s*")
TAG = re.compile(r"\[[^\]]*\]")
WORDS_PER_MINUTE = 160


def spoken_text(raw: str) -> str:
    lines: list[str] = []
    for line in raw.splitlines():
        line = SPEAKER.sub("", line, count=1)
        line = TAG.sub("", line)
        stripped = line.strip()
        if stripped:
            lines.append(stripped)
    return "\n".join(lines)


def count(raw: str) -> dict:
    words = spoken_text(raw).split()
    n = len(words)
    return {
        "spoken_words": n,
        "minutes_at_160": round(n / WORDS_PER_MINUTE, 1),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path, help="Path to the episode txt")
    parser.add_argument("-o", type=Path, help="Write JSON here instead of stdout")
    parser.add_argument("--verbose", action="store_true", help="Print the stripped text to stderr")
    args = parser.parse_args(argv)

    if not args.episode.is_file():
        print(f"error: not a file: {args.episode}", file=sys.stderr)
        return 2

    raw = args.episode.read_text(encoding="utf-8")
    if args.verbose:
        print(spoken_text(raw), file=sys.stderr)
    payload = json.dumps(count(raw), ensure_ascii=False)
    if args.o:
        args.o.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
