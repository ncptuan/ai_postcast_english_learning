"""Write words.json: the time of every script word in a lesson's audio.

Usage: python3 align_words.py <script.txt> <audio 16 kHz mono wav> <out words.json> [out heard.json]
heard.json lists, for each line that differs, the script words not heard and the words heard instead.
Needs faster-whisper on PYTHONPATH. Words are the script's words, never Whisper's.
Whisper often starts a word inside the silence before it, so a word next to a
silence is moved to where the voice really starts.
"""

import json
import sys
from pathlib import Path

import numpy as np

import align_cues

FRAME = 0.01  # seconds
QUIET_DB = -40.0
MIN_SILENCE = 0.2  # shorter gaps can be the closed part of a t, p or k
SLACK = 0.2  # how far Whisper may overlap the word before a silence
LATE = 0.4  # how late Whisper may start a word after a silence
MISSED_TAIL = 0.3  # a gap shorter than this before a silence holds no missed word


def find_silences(audio, rate=16000):
    """Return (start, end) of every quiet stretch, in seconds."""
    size = int(rate * FRAME)
    frames = audio[: len(audio) // size * size].reshape(-1, size)
    level = 20 * np.log10(np.sqrt(np.mean(frames**2, axis=1)) + 1e-7)
    edges = np.flatnonzero(np.diff(np.concatenate([[False], level < QUIET_DB, [False]]).astype(int)))
    pairs = [(float(a * FRAME), float(b * FRAME)) for a, b in zip(edges[::2], edges[1::2])]
    return [(a, b) for a, b in pairs if b - a >= MIN_SILENCE]


def snap(words, silences):
    """Move each word that follows a silence to the end of that silence."""
    for i, word in enumerate(words):
        if word["t0"] is None:
            continue
        before = words[i - 1] if i else None
        for start, end in silences:
            early = start - SLACK <= word["t0"] < end and start < word["t1"]
            # The word's own tail can touch the silence after it. That is not a start.
            if early and start > word["t0"] and word["t1"] - end < start - word["t0"]:
                word["t1"] = min(word["t1"], start)
                continue
            late = end <= word["t0"] <= end + LATE and (
                before is None or (before["t1"] is not None and before["t1"] <= end)
            )
            if not (early or late):
                continue
            length = word["t1"] - word["t0"]
            word["t0"] = end
            if word["t1"] <= end:
                after = next((w["t0"] for w in words[i + 1:] if w["t0"] is not None and w["t0"] > end), end + length)
                word["t1"] = min(end + length, after)
            if before and before["t1"] is not None and before["t0"] < start:
                before["t1"] = min(before["t1"], start)
            break


def fill(words, silences=()):
    """Give words Whisper missed an even share of the speech around them."""
    i = 0
    while i < len(words):
        if words[i]["t0"] is not None:
            i += 1
            continue
        j = i
        while j < len(words) and words[j]["t0"] is None:
            j += 1
        left = words[i - 1]["t1"] if i else 0.0
        right = words[j]["t0"] if j < len(words) else left + 0.3 * (j - i)
        for start, end in silences:
            if start - MISSED_TAIL <= left < end < right:
                left = end
            elif left < start < right <= end + 0.02:
                right = start
        step = max(0.0, right - left) / (j - i)
        for k in range(i, j):
            words[k]["t0"] = left + step * (k - i)
            words[k]["t1"] = left + step * (k - i + 1)
            words[k]["guessed"] = True
        i = j


# The same words, said short or long: "we are, we're" and "we are, where" are one thing to a listener.
LONG = {"im": "i am", "youre": "you are", "your": "you are", "were": "we are", "where": "we are", "theyre": "they are", "there": "they are",
        "their": "they are", "hes": "he is", "shes": "she is", "its": "it is", "ive": "i have", "youve": "you have", "weve": "we have", "theyve": "they have"}


def echoes(tokens):
    """{phrase: how often it stands right after itself}. "we work we work" has one echo of "we work"."""
    flat, found = " ".join(LONG.get(t, t) for t in tokens).split(), {}
    for size in range(2, 7):
        for i in range(len(flat) - 2 * size + 1):
            if flat[i:i + size] == flat[i + size:i + 2 * size]:
                phrase = " ".join(flat[i:i + size])
                found[phrase] = found.get(phrase, 0) + 1
    return found


def differences(words, script_words, heard, links):
    """{line: {"missed": [...], "extra": [...], "words": n}} for lines the listener did not hear as written.

    "twice" lists what the voice said once more than the script: right after saying it, or as an extra phrase of the
    same line somewhere else, like "I work. You work. They work. You work."
    """
    found, size = {}, {}
    line_of = [words[i]["line"] for i, _ in script_words]
    for line in line_of:
        size[line] = size.get(line, 0) + 1
    def at(line):
        return found.setdefault(line, {"missed": [], "extra": [], "words": size[line]})
    for src, (_, token) in enumerate(script_words):
        if src not in links:
            at(line_of[src])["missed"].append(token)
    owner = {dst: line_of[src] for src, dst in links.items()}
    line, said, runs = line_of[0], {}, {}
    for dst, word in enumerate(heard):
        line = owner.get(dst, line)
        said.setdefault(line, []).append(word["t"])
        if dst not in owner:
            at(line)["extra"].append(word["t"])
            if dst and dst - 1 not in owner and runs.get(line):
                runs[line][-1].append(word["t"])
            else:
                runs.setdefault(line, []).append([word["t"]])
    for line in found:
        own = [token for i, token in script_words if words[i]["line"] == line]
        wanted, text = echoes(own), f" {' '.join(LONG.get(t, t) for t in own)} "
        twice = [phrase for phrase, n in echoes(said.get(line, [])).items() if n > wanted.get(phrase, 0)]
        twice = twice or [" ".join(run) for run in runs.get(line, []) if len(run) > 1 and f" {' '.join(run)} " in f" {' '.join(own)} "]
        if twice and found[line]["extra"]:
            found[line]["twice"] = [max(reversed(twice), key=lambda phrase: text.count(f" {phrase} "))]   # "we work", not "work we"
    return dict(sorted(found.items()))


def main():
    script, wav, out = sys.argv[1:4]
    lines = align_cues.spoken_lines(script)
    words = [{"line": n, "w": w} for n, line in enumerate(lines, 1) for w in line["text"].split()]
    script_words = [(i, t) for i, word in enumerate(words) for t in align_cues.tokens(word["w"])]

    import faster_whisper.transcribe as tr
    tr.decode_audio = align_cues.decode_audio
    from faster_whisper import WhisperModel

    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    segments, _ = model.transcribe(wav, word_timestamps=True, language="en", vad_filter=False)
    heard = [
        {"t": t, "s": w.start, "e": w.end}
        for s in segments for w in s.words or [] for t in align_cues.tokens(w.word)
    ]
    links = align_cues.align(script_words, heard)
    hits = {}
    for src, dst in links.items():
        hits.setdefault(script_words[src][0], []).append(heard[dst])
    for i, word in enumerate(words):
        found = hits.get(i)
        word["t0"] = min(h["s"] for h in found) if found else None
        word["t1"] = max(h["e"] for h in found) if found else None
    silences = find_silences(align_cues.decode_audio(wav))
    snap(words, silences)
    fill(words, silences)
    for word in words:
        word["t0"], word["t1"] = round(float(word["t0"]), 3), round(float(word["t1"]), 3)
    Path(out).write_text(json.dumps(words, indent=1) + "\n")

    if len(sys.argv) > 4:
        found = differences(words, script_words, heard, links)
        Path(sys.argv[4]).write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n")
    missed = [w for w in words if w.get("guessed")]
    print(f"words {len(words)}  matched {len(words) - len(missed)}  guessed {len(missed)}")
    for w in missed:
        print(f"  line {w['line']:02d} {w['t0']:.2f} {w['w']}")
    print("heard:", " ".join(h["t"] for h in heard))


if __name__ == "__main__":
    main()
