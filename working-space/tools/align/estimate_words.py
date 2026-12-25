"""Write a words.json with guessed times, so a chalkboard can be checked before the voice exists.

Usage: python3 estimate_words.py <lesson script.txt> <out words.json>
align_words.py replaces the file once there is audio. Same words and line numbers, other times.
"""

import json
import re
import sys
from pathlib import Path

import align_cues

LETTER, WORD, GAP = 0.054, 0.1, 0.35   # seconds; fitted to the lessons already recorded
STOP = {",": 0.25, ".": 0.48, "?": 0.48, "!": 0.48, ":": 0.35, ";": 0.35}


def pauses(script):
    """Seconds of silence written after each spoken line, by line number."""
    found, line = {}, 0
    for raw in Path(script).read_text(encoding="utf-8").splitlines():
        pause = re.fullmatch(r"\[pause ([\d.]+)\]", raw.strip())
        if pause:
            found[line] = found.get(line, 0) + float(pause[1])
        elif re.match(r"^[A-Z][\w .'-]*:\s", raw):
            line += 1
    return found


def estimate(script):
    after, now, words = pauses(script), 0.0, []
    for n, line in enumerate(align_cues.spoken_lines(script), 1):
        for w in line["text"].split():
            length = WORD + LETTER * len(re.sub(r"\W", "", w))
            words.append({"line": n, "w": w, "t0": round(now, 3), "t1": round(now + length, 3)})
            now += length + STOP.get(w.rstrip("\"'”’")[-1:], 0)
        now += GAP + after.get(n, 0)
    return words


if __name__ == "__main__":
    words = estimate(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(words, indent=1) + "\n")
    print(f"estimated {len(words)} words, {words[-1]['t1']:.0f} s")
