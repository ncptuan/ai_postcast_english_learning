"""Build cues.json: each script line, timed against the episode audio.

Whisper is not kept in the lesson. This writes only the small cue file.
Requires faster-whisper on PYTHONPATH and a 16 kHz mono wav as the second argument.
"""

import json
import re
import sys
import unicodedata
import wave
from pathlib import Path


def decode_audio(input_file, sampling_rate=16000, split_stereo=False):
    import numpy as np  # here, so estimate_words.py runs without it

    with wave.open(input_file) as handle:
        rate = handle.getframerate()
        raw = handle.readframes(handle.getnframes())
    if rate != sampling_rate:
        raise SystemExit(f"wav is {rate} Hz, expected {sampling_rate}")
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def spoken_lines(script_path):
    lines = []
    for raw in Path(script_path).read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        name, sep, rest = line.partition(":")
        if not sep:
            continue
        text = re.sub(r"\[[^\]]+\]\s*", "", rest).strip()
        lines.append({"speaker": name.strip(), "text": text})
    return lines


def tokens(text):
    text = unicodedata.normalize("NFKD", text.lower())   # Lucía is heard as lucia
    text = "".join(c for c in text if not unicodedata.combining(c)).replace("’", "'")
    text = text.replace("'", "")
    return re.findall(r"[a-z0-9]+", text)


def distance(a, b):
    if abs(len(a) - len(b)) > 2:
        return 9
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def close(a, b):
    if a == b:
        return True
    if min(len(a), len(b)) < 4:
        return False
    return distance(a, b) <= (2 if min(len(a), len(b)) >= 7 else 1)


def align(script_words, heard):
    n, m = len(script_words), len(heard)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    back = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = i * 14
        back[i][0] = 1
    for j in range(1, m + 1):
        dp[0][j] = j * 10
        back[0][j] = 2
    for i in range(1, n + 1):
        sw = script_words[i - 1][1]
        for j in range(1, m + 1):
            same = close(sw, heard[j - 1]["t"])
            match = dp[i - 1][j - 1] + (0 if same else 30)
            drop_script = dp[i - 1][j] + 14
            drop_heard = dp[i][j - 1] + 10
            best = match
            how = 3 if same else 4
            if drop_script < best:
                best, how = drop_script, 1
            if drop_heard < best:
                best, how = drop_heard, 2
            dp[i][j] = best
            back[i][j] = how
    links = {}
    i, j = n, m
    while i > 0 or j > 0:
        how = back[i][j]
        if how == 3:
            links[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif how == 4:
            i, j = i - 1, j - 1
        elif how == 1:
            i -= 1
        else:
            j -= 1
    return links


def main():
    lesson_dir = Path(sys.argv[1]).resolve()
    wav = sys.argv[2]
    lesson = json.loads((lesson_dir / "lesson.json").read_text())
    lines = spoken_lines(lesson_dir / lesson["script"])
    script_words = []
    for index, line in enumerate(lines):
        for token in tokens(line["text"]):
            script_words.append((index, token))

    import faster_whisper.transcribe as tr
    tr.decode_audio = decode_audio
    from faster_whisper import WhisperModel

    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    segments, _info = model.transcribe(wav, word_timestamps=True, language="en", vad_filter=False)
    heard = []
    for segment in segments:
        for word in segment.words or []:
            for token in tokens(word.word):
                heard.append({"t": token, "s": word.start, "e": word.end})

    links = align(script_words, heard)
    grouped = {i: [] for i in range(len(lines))}
    for src, dst in links.items():
        grouped[script_words[src][0]].append(heard[dst])

    cues = []
    weak = []
    for index, line in enumerate(lines):
        words = tokens(line["text"])
        hits = grouped[index]
        if hits:
            start = min(item["s"] for item in hits)
            end = max(item["e"] for item in hits)
            ratio = len(hits) / max(1, len(words))
        else:
            start = end = None
            ratio = 0
        cue = {"speaker": line["speaker"], "text": line["text"], "start": start, "end": end}
        cues.append(cue)
        if ratio < 0.55 or (start is not None and (end - start) / max(1, len(words)) > 1.15):
            weak.append((index + 1, ratio, cue["text"][:70]))

    # Fill a line Whisper missed from the locked lines on either side.
    for index, cue in enumerate(cues):
        if cue["start"] is not None:
            continue
        prev_i = next((k for k in range(index - 1, -1, -1) if cues[k]["end"] is not None), None)
        next_i = next((k for k in range(index + 1, len(cues)) if cues[k]["start"] is not None), None)
        left = cues[prev_i]["end"] if prev_i is not None else 0
        right = cues[next_i]["start"] if next_i is not None else left + 3
        begin = prev_i + 1 if prev_i is not None else 0
        end = next_i if next_i is not None else len(cues)
        slot = [k for k in range(begin, end) if cues[k]["start"] is None]
        weights = [max(1, len(tokens(cues[k]["text"]))) for k in slot]
        span = max(0.2, right - left)
        cursor = left
        for k, weight in zip(slot, weights):
            piece = span * weight / sum(weights)
            cues[k]["start"] = round(cursor, 3)
            cues[k]["end"] = round(cursor + piece, 3)
            cursor += piece

    for index, cue in enumerate(cues):
        cue["start"] = round(float(cue["start"]), 3)
        cue["end"] = round(float(cue["end"]), 3)
        if index + 1 < len(cues) and cues[index + 1]["start"] is not None:
            cue["end"] = round(min(cue["end"], cues[index + 1]["start"] - 0.04), 3)
        if cue["end"] <= cue["start"]:
            cue["end"] = round(cue["start"] + 0.25, 3)

    (lesson_dir / "cues.json").write_text(json.dumps(cues, indent=1) + "\n")
    matched = sum(len(v) for v in grouped.values())
    print(f"lines {len(cues)}  words {matched}/{len(script_words)}")
    print(f"span {cues[0]['start']:.2f} -> {cues[-1]['end']:.2f}")
    if weak:
        print(f"check {len(weak)} lines")
        for item in weak[:25]:
            print(f"  {item[0]:03d} {item[1]:.2f} {item[2]}")


if __name__ == "__main__":
    main()
