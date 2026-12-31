"""Stage 2: from approved content to a pull request with the recordings and the videos. No Claude.

    stage2.py prep [--episode "A2-03" | --since COMMIT] [--side both|podcast|lesson] [--again]   what may be made
    stage2.py voice A2-03 podcast|lesson [--redo 14,33]           record, listen back, time the words
    stage2.py render A2-03 podcast|lesson long|short              one video
    stage2.py finish A2-03 [--side lesson] [--no-remote]          check everything, commit, open the pull request
    stage2.py stash A2-03                                         a broken job: its text files into $STAGE2_OUT
    stage2.py rescue A2-03 [--side lesson]                        push them to a -partial branch, no pull request
    stage2.py get A2-03                                on the Mac: fetch the videos

`prep --episode "A1-02 A1-03" --side lesson` takes many IDs: each lesson is made on its own machines and gets its own
pull request. A podcast is made one ID at a time, because a new guest's voice is picked from the voices on main.

The jobs run on different machines. Each leaves its files in $STAGE2_OUT, laid out like working-space/, and
`finish` finds them all there. mp3 and mp4 never go into git. The workflow
carries them through the private R2 bucket in _work/{ID}/{run}/{part}/. `finish` leaves the videos in {ID}/ and
removes that run's _work.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(HERE), str(HERE.parent / "align"), str(HERE.parent / "status"), str(HERE.parent / "voice")]
import align_cues  # noqa: E402
import narron_paths as P  # noqa: E402
import pair_status  # noqa: E402
import voicebox_engine  # noqa: E402
from stage1 import BOT, git_env, say  # noqa: E402

WS = P.WORKSPACE
SIDES = ("podcast", "lesson")
CHOICES = ("both", *SIDES)
TAKES = 3
VOICES = "tools/voice/voicebox_voices.json"
FORM = {("podcast", "long"): "landscape", ("podcast", "short"): "portrait", ("lesson", "long"): "landscape", ("lesson", "short"): "vertical"}
SIZE = {"long": (1920, 1080), "short": (1080, 1920)}
R2 = HERE.parent / "ci/r2.sh"
WHAT = {"podcast": "Podcast", "lesson": "Lesson", "long": "ngang (YouTube)", "short": "dọc (TikTok, Reels)"}
CHALK = HERE.parent / "render/chalk/render.mjs"


def sides_of(choice: str) -> tuple[str, ...]:
    return SIDES if choice == "both" else (choice,)


def python(which: str) -> str:
    """The interpreter that holds the voice models or the listener."""
    own = Path.home() / f".venvs/{which}/bin/python"
    return os.environ.get(f"{which.upper()}_PY") or (str(own) if own.is_file() else sys.executable)


def run(*args, env: dict | None = None, show: bool = True) -> str:
    """Run a tool and give back what it printed. Its last lines come with the error when it fails."""
    lines = []
    with subprocess.Popen([str(a) for a in args], cwd=ROOT, env=os.environ | (env or {}), text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as p:
        for line in p.stdout:
            lines.append(line)
            if show:
                print(line, end="", flush=True)
    if p.returncode:
        raise SystemExit(f"{Path(str(args[1])).name} lỗi:\n{''.join(lines)[-1500:]}")
    return "".join(lines)


def seconds(file: Path) -> float:
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file, show=False))


def clock(t: float) -> str:
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def rel(path: Path) -> str:
    return str(path.relative_to(WS))


def keep(*files: Path) -> None:
    """Put files where the workflow collects them, in the same layout as working-space/."""
    if os.environ.get("STAGE2_OUT"):
        for f in files:
            to = Path(os.environ["STAGE2_OUT"]) / rel(f)
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, to)


def note_file(ident: str, name: str) -> Path:
    return WS / "episodes/scenario" / ident / "auto" / f"stage2-{name}.json"


def write_note(ident: str, name: str, note: dict) -> None:
    path = note_file(ident, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(note, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    keep(path)


# ---------------------------------------------------------------- prep
def newly_merged(since: str) -> list[tuple[str, str]]:
    """(ID, which side) for each stage 1 state that changed since a commit."""
    names = run("git", "diff", "--name-only", since, "HEAD", show=False).splitlines()
    hits = [re.fullmatch(r"working-space/episodes/scenario/([A-Z0-9]+-\d{2})/auto/stage1\.json", n) for n in names]
    return [(m[1], json.loads((ROOT / m[0]).read_text(encoding="utf-8")).get("only") or "both") for m in hits if m and (ROOT / m[0]).is_file()]


def approved(ws: Path, course: str, ident: str, side: str) -> bool:
    """This side has an approved video, and nothing in git that it was made from has changed since."""
    stamps = pair_status.read_stamps(ws, course, ident)
    made_from = stamps.get(f"{side}.audio", {}) | stamps.get(f"{side}.video", {})
    return f"{side}.video" in stamps and all(pair_status.digest(ws / name) in (None, old) for name, old in made_from.items())   # None: an mp3, not in git


def board_strays(ws: Path, ident: str) -> list[str]:
    """Places in board.json that name no word of the lesson script. A board made for older words has many."""
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())   # as in board.js
    said = [[norm(w) for w in line["text"].split()] for line in align_cues.spoken_lines(P.script(ws, ident, "lesson"))]
    strays = []
    for op in json.loads((P.video_dir(ws, ident, "lesson") / "board.json").read_text(encoding="utf-8"))["ops"]:
        spots = ([op["at"]] if "at" in op else []) + ([f"{op['line']}:{op.get('from', '^')}"] if "write" in op else [])
        for spot in spots:
            line, word, nth = (spot.split(":") + ["1"])[:3]
            words = said[int(line) - 1] if 0 < int(line) <= len(said) else []
            if not words or (word != "^" and words.count(norm(word)) < int(nth)):
                strays.append(spot)
    return strays


def why_not(ws: Path, ident: str, sides: tuple[str, ...] = SIDES, again: bool = False) -> str:
    """Why these sides of this ID may not be made yet, or an empty string."""
    if not P.ID.fullmatch(ident):
        return f"ID không đúng dạng: {ident!r}"
    ep = ws / "episodes/scenario" / ident
    try:
        now = pair_status.status(ws, ident)
    except ValueError as exc:
        return str(exc)
    state = json.loads((ep / "auto/stage1.json").read_text(encoding="utf-8")) if (ep / "auto/stage1.json").is_file() else None
    if state and state.get("dry_run"):
        return "nội dung này là dữ liệu chạy thử"
    if state and "pack" not in state["done"]:
        return "stage 1 chưa xong: chạy tiếp stage 1 với ID này tới hết bước pack rồi merge"
    for side in sides:
        for stage in ("write", "publish"):   # an upload set older than a corrected line is still usable
            if now[side][stage]["state"] not in (("co",) if stage == "write" else ("co", "cu")):
                return f"{side}: phần {pair_status.STAGE_NAMES[stage]} chưa đủ: {now[side][stage]['missing'] or now[side][stage]['changed']}"
    if now["link"]["state"] != "dat":
        return f"podcast và lesson chưa khớp nhau: {now['link']['problems']}"
    for side, name in (("podcast", "lesson.json"), ("lesson", "board.json")):
        if side in sides and not (P.video_dir(ws, ident, side) / name).is_file():
            return f"{side}: thiếu {name}"
    if "lesson" in sides and (strays := board_strays(ws, ident)):
        return f"lesson: bảng phấn làm cho lời cũ, {len(strays)} chỗ không có trong kịch bản: {', '.join(strays[:4])}"
    made = [s for s in sides if approved(ws, now["course"], ident, s)]
    if made and not again:
        return f"{', '.join(made)} đã có video được duyệt. Muốn làm lại thì tick ô làm lại"
    return ""


def choose(wanted: list[tuple[str, str]], refuse) -> tuple[list[tuple[str, str]], list[str]]:
    """What this run makes, and why the rest is not made. `refuse(ident, side)` gives the reason or an empty string."""
    go, left = [], []
    for ident, side in wanted:
        podcast = next((i for i, s in go if s != "lesson"), "")
        if side != "lesson" and podcast:
            left.append(f"{ident}: mỗi lượt chỉ dựng podcast của một ID. Merge xong {podcast} rồi chạy tay cho {ident}")
        elif why := refuse(ident, side):
            left.append(f"{ident} chưa làm được stage 2: {why}")
        else:
            go.append((ident, side))
    return go, left


def prep(a) -> int:
    asked = list(dict.fromkeys(filter(None, re.split(r"[\s,;]+", a.episode))))
    wanted = [(ident, a.side) for ident in asked] if asked else newly_merged(a.since) if a.since else []
    if not wanted:
        say("Không có ID nào vừa được duyệt.")
        return 0
    if a.redo and len(asked) > 1:
        raise SystemExit("Đọc lại từng câu thì mỗi lượt một ID, vì số câu của mỗi bài một khác.")
    go, left = choose(wanted, lambda ident, side: why_not(WS, ident, sides_of(side), a.again))
    say(f"## Stage 2: {', '.join(f'{i} (chỉ {s})' if s != 'both' else i for i, s in go) or 'không có gì để làm'}")
    for line in left:
        say(f"- **{line}**")
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::{line}")
    for ident, side in go:
        for name, voice in cast(WS, ident, sides_of(side)).items():
            say(f"- {ident}: giọng mới, {name} dùng `{voice}`")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"episodes={json.dumps([{'id': i, 'side': s} for i, s in go])}\n")
    return 0 if go else 1


# ---------------------------------------------------------------- voice
def cast(ws: Path, ident: str, sides: tuple[str, ...] = SIDES) -> dict[str, str]:
    """Give every new speaker a Kokoro voice: the least used of the right sex. The same answer on every machine."""
    if "podcast" not in sides:   # a lesson has no guest: its one voice is in lesson_voices.json
        return {}
    path = ws / VOICES
    voices = json.loads(path.read_text(encoding="utf-8"))
    pool = json.loads((ws / "tools/voice/kokoro_pool.json").read_text(encoding="utf-8"))
    speakers = list(dict.fromkeys(line["speaker"] for line in align_cues.spoken_lines(P.script(ws, ident, "podcast"))))
    added = {}
    for name in (s for s in speakers if s not in voices):
        guest = ws / "episodes/scenario" / ident / "podcast/guest_into.md"
        sexes = dict(re.findall(r"^\|\s*Tên\s*\|\s*(.+?)\s*\|\s*\n\|\s*Giới tính\s*\|\s*(nam|nữ)\b", guest.read_text(encoding="utf-8"), re.M | re.I))
        sex = {k.split(" ")[0]: v.lower() for k, v in sexes.items()}.get(name.split(" ")[0])
        if not sex:
            raise SystemExit(f"{name} chưa có giọng, và guest_into.md không ghi giới tính của {name}. Thêm một dòng vào {VOICES}.")
        used = [v.get("kokoro") for v in voices.values()]
        last = {v: i for i, v in enumerate(used)}   # among equals, the one heard longest ago
        voice = min(pool["male" if sex == "nam" else "female"], key=lambda v: (used.count(v), last.get(v, -1)))
        voices[name] = added[name] = {"kokoro": voice}
    if added:   # one line for each, so the file keeps its shape
        text = path.read_text(encoding="utf-8").rstrip()
        text = text[: text.rindex("}")].rstrip() + "".join(f',\n  {json.dumps(n, ensure_ascii=False) + ":":<10} {json.dumps(v)}' for n, v in added.items()) + "\n}\n"
        assert json.loads(text) == voices
        path.write_text(text, encoding="utf-8")
    return {n: v["kokoro"] for n, v in added.items()}


def names_in(lines: list[dict]) -> set[str]:
    """Words with a capital inside a sentence. A listener often spells a name wrong when the voice is right."""
    found = {t for line in lines for t in align_cues.tokens(line["speaker"])}
    for line in lines:
        for before, word in re.findall(r"(\S+)\s+(?=([A-Z]\S+))", line["text"]):
            if before[-1] not in ".?!:\"”" and not re.match(r"I\b", word):
                found.update(align_cues.tokens(word))
                found.update(align_cues.tokens(re.sub(r"['’]s\b", "", word)))
    return found


SHORT = {"am": "m", "is": "s", "has": "s", "are": "re", "have": "ve", "will": "ll", "would": "d", "not": "nt"}


def joined(tokens: list[str]) -> str:
    """i am -> im: the same words, said long or short."""
    return "".join(SHORT.get(t, t) if i else t for i, t in enumerate(tokens))


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()


def spelled(token: str) -> list[str]:
    """43 -> forty three. The listener writes digits where the script has words."""
    if not token.isdecimal() or int(token) > 99:
        return [token]
    n = int(token)
    return [ONES[n]] if n < 20 else [TENS[n // 10 - 2]] + ([ONES[n % 10]] if n % 10 else [])


def faults(found: dict, names: set[str]) -> int:
    """How many words of a line were really read otherwise. Names, digits and joined words do not count."""
    missed, extra = list(found["missed"]), []
    for t in (w for token in found["extra"] for w in spelled(token)):
        if t in missed and t not in found["extra"]:   # the same number, written in digits
            missed.remove(t)
        else:
            extra.append(t)
    if missed and extra and (joined(missed) == joined(extra) or align_cues.close("".join(missed), "".join(extra))):
        return 0
    odd = [t for t in missed if t in names]
    plain = [t for t in missed if t not in names]
    heard = max(0, len(extra) - 2 * len(odd))   # one name can be heard as two words
    return max(len(plain), heard)


def misread(found: dict, names: set[str]) -> bool:
    """A phrase said twice is always a mistake: a learner hears it at once, and it can be only two words long."""
    n = faults(found, names)
    return bool(found.get("twice")) or n >= 3 or (n >= 2 and n / found["words"] >= 0.3)


def parts_of(ident: str, side: str, line: int) -> list[Path]:
    folder = P.audio(WS, ident, side).parent / f"{P.name(ident, side)}-local-parts"
    return sorted(folder.glob(f"{line:03d}_*.wav"))


def record(ident: str, side: str, take: int, gaps: dict[int, float] | None = None) -> None:
    extra = (["--tempo", "0.85"] if side == "lesson" else []) + (["--gaps", json.dumps(gaps)] if gaps else [])
    run(python("voice"), "-W", "ignore", WS / "tools/voice/render_dialogue.py", P.script(WS, ident, side), "--engine", "local", "--force", *extra,
        env={"NARRON_TAKE": str(take)})


def listen(ident: str, side: str, tmp: Path) -> tuple[list[dict], dict[int, dict]]:
    """Time every word, and tell which lines were not heard as written."""
    run("ffmpeg", "-v", "error", "-y", "-i", P.audio(WS, ident, side), "-ac", "1", "-ar", "16000", tmp / "a.wav")
    said = run(python("align"), WS / "tools/align/align_words.py", P.script(WS, ident, side), tmp / "a.wav", tmp / "words.json", tmp / "heard.json", show=False)
    print(next((x for x in said.splitlines() if x.startswith("words ")), ""), flush=True)
    return json.loads((tmp / "words.json").read_text()), {int(k): v for k, v in json.loads((tmp / "heard.json").read_text()).items()}


def best_takes(ident: str, side: str, tmp: Path, take: int, redo: list[int]):
    """Record, listen, and read a wrong line again, up to TAKES times. Each line keeps its best reading."""
    lines = align_cues.spoken_lines(P.script(WS, ident, side))
    names, voices = names_in(lines), voicebox_engine.voices_of((WS / VOICES).parent, side)
    for n in redo:
        if not 1 <= n <= len(lines):
            raise SystemExit(f"{side} chỉ có {len(lines)} câu, không có câu {n}")
        for f in parts_of(ident, side, n):
            f.unlink()
    record(ident, side, take)
    words, heard = listen(ident, side, tmp)
    def badness(f: dict) -> int:
        return faults(f, names) + (10 if f.get("twice") else 0)
    count = {n: badness(f) for n, f in heard.items()}
    def doubtful(f: dict) -> bool:   # every word is there and one more: "I'm all". Worth another reading, not a warning
        return misread(f, names) or bool(f["extra"] and not f["missed"])
    # Kokoro reads the same words the same way every time, so only Narron's cloned voice is worth another try.
    bad = [n for n, f in heard.items() if doubtful(f) and "kokoro" not in voices[lines[n - 1]["speaker"]]]
    again, best = sorted(bad), {}
    for more in range(1, TAKES):
        if not bad:
            break
        print(f"thu lại câu {bad}", flush=True)
        for n in bad:
            for f in parts_of(ident, side, n):
                if n not in best or count.get(n, 0) < best[n][0]:
                    best[n] = (count.get(n, 0), f, f.read_bytes())
                f.unlink()
        record(ident, side, take * 100 + more)
        words, heard = listen(ident, side, tmp)
        count = {n: badness(f) for n, f in heard.items()}
        bad = [n for n in bad if n in heard and doubtful(heard[n])]
    worse = [n for n in best if best[n][0] < count.get(n, 0)]
    if worse:
        for n in worse:
            best[n][1].write_bytes(best[n][2])
        record(ident, side, take)
        words, heard = listen(ident, side, tmp)
    return lines, words, heard, names, again


def silence_needed(ident: str) -> dict[int, float]:
    """{line: seconds} the voice has to wait there, so that the last chalk stands a second before the board is wiped."""
    said = run("node", CHALK, P.video_dir(WS, ident, "lesson"), "holds", show=False)
    return {int(n): s for n, s in json.loads(re.search(r"^silence before lines: (\{.*\})$", said, re.M)[1]).items()}


def later(words: list[dict], gaps: dict[int, float]) -> list[dict]:
    """The same word times after that silence was added."""
    return [w | {k: round(w[k] + sum(s for n, s in gaps.items() if n <= w["line"]), 3) for k in ("t0", "t1")} for w in words]


def breathe(ident: str, words: list[dict], take: int) -> tuple[list[dict], dict[int, float]]:
    """Give the viewer time to read. Only silence is added, between lines that are already read."""
    path, mp3 = P.video_dir(WS, ident, "lesson") / "words.json", P.audio(WS, ident, "lesson")
    path.write_text(json.dumps(words, indent=1) + "\n")
    if gaps := silence_needed(ident):
        before = seconds(mp3)
        record(ident, "lesson", take, gaps)
        if abs(seconds(mp3) - before - sum(gaps.values())) > 0.2:
            raise SystemExit(f"tiếng dài thêm {seconds(mp3) - before:.2f} giây, cần {sum(gaps.values()):.2f}: mốc từng từ sẽ lệch")
        words = later(words, gaps)
        path.write_text(json.dumps(words, indent=1) + "\n")
    return words, gaps


def check_cues(path: Path) -> list[dict]:
    script = ROOT / "skills/create_video_and_thumbnails/narron-video/scripts/check_cues.py"
    done = subprocess.run([sys.executable, str(script), str(path)], capture_output=True, text=True)
    return json.loads(done.stdout)["flags"]


def mend_cues(cues: list[dict], words: list[dict], flagged: list[int]) -> None:
    """Time a flagged subtitle again from the word times, which come from a better listener."""
    for n in flagged:
        own = [w for w in words if w["line"] == n]
        cues[n - 1]["start"], cues[n - 1]["end"] = own[0]["t0"], own[-1]["t1"]
        if n > 1:
            cues[n - 2]["end"] = max(cues[n - 2]["start"] + 0.05, min(cues[n - 2]["end"], own[0]["t0"] - 0.04))
        if n < len(cues):
            cues[n - 1]["end"] = max(own[0]["t0"] + 0.05, min(own[-1]["t1"], cues[n]["start"] - 0.04)) if cues[n]["start"] > own[0]["t0"] else own[-1]["t1"]
        cues[n - 1] |= {k: round(cues[n - 1][k], 3) for k in ("start", "end")}


def voice(a) -> int:
    ident, side, gaps = a.id, a.side, {}
    cast(WS, ident, (side,))
    folder, mp3 = P.video_dir(WS, ident, side), P.audio(WS, ident, side)
    redo = [int(n) for n in re.findall(r"\d+", a.redo)]
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        lines, words, heard, names, again = best_takes(ident, side, tmp, a.take, redo)
        if side == "lesson":
            words, gaps = breathe(ident, words, a.take)
            keep(folder / "words.json")
        else:
            run(python("align"), WS / "tools/align/align_cues.py", folder, tmp / "a.wav")
            path = folder / "cues.json"
            if flagged := [f["line"] for f in check_cues(path)]:
                cues = json.loads(path.read_text())
                mend_cues(cues, words, flagged)
                path.write_text(json.dumps(cues, indent=1) + "\n")
                print(f"căn lại phụ đề câu {flagged}", flush=True)
                if left := check_cues(path):
                    raise SystemExit(f"phụ đề vẫn lệch ở câu {[f['line'] for f in left]}: {left[0]['reasons']}")
            keep(path)
    start = {}
    for w in words:
        start.setdefault(w["line"], w["t0"])
    odd = [{"line": n, "at": clock(start[n]), "who": lines[n - 1]["speaker"], "text": lines[n - 1]["text"], "missed": f["missed"], "extra": f["extra"], "twice": f.get("twice", []),
            "misread": misread(f, names)} for n, f in heard.items()]
    dur = seconds(mp3)
    write_note(ident, f"voice-{side}", {"seconds": round(dur, 2), "lines": len(lines), "words": len(words), "again": again, "listen": odd})
    keep(mp3)
    wrong = sum(o["misread"] for o in odd)
    say(f"- {ident} {WHAT[side]}: {clock(dur)}, {len(lines)} câu, thu lại {len(again)} câu, còn {wrong} câu nghi đọc sai, {len(odd) - wrong} chỗ nên nghe lại"
        + (f", thêm {sum(gaps.values()):.0f} giây lặng ở {len(gaps)} chỗ lau bảng" if gaps else ""))
    return 0


# ---------------------------------------------------------------- render
def board_warnings(said: str) -> list[str]:
    """What the chalkboard says about itself once the real times are in."""
    found = []
    if (m := re.search(r"^early (\d+)", said, re.M)) and int(m[1]):
        found.append(f"{m[1]} chữ hiện trước lời")
    if (m := re.search(r"words over 0\.35 s late: (\[.*\])", said)) and m[1] != "[]":
        found.append(f"chữ hiện muộn hơn lời: {m[1][:200]}")
    if (m := re.search(r"^subtitles over chalk: (.*)$", said, re.M)) and m[1] != "none":
        found.append(f"phụ đề đè lên hình phấn: {m[1][:200]}")
    if (m := re.search(r"^chalk on chalk: (.*)$", said, re.M)) and m[1] != "none":
        found.append(f"chữ hay hình phấn đè lên nhau: {m[1][:200]}")
    if (m := re.search(r"^wiped too soon: (\[.*\])$", said, re.M)) and (soon := [x for x in json.loads(m[1]) if x[2] < 0.7]):   # the author's limit is 1 s, with guessed times
        found.append("viết xong bị lau quá nhanh: " + "; ".join(f"câu {at.split(':')[0]} «{what[:60]}» đứng {stood} giây" for at, what, stood in soon[:4]))
    return found


def sheet(video: Path, out: Path, form: str, dur: float) -> None:
    """Twelve frames of the video in one small picture, for the pull request."""
    out.parent.mkdir(parents=True, exist_ok=True)
    wide, tile = ("384:-2", "4x3") if form == "long" else ("200:-2", "6x2")
    run("ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"fps=12/{dur:.3f},scale={wide},tile={tile}", "-frames:v", "1", "-q:v", "5", out)


def render(a) -> int:
    ident, side, form = a.id, a.side, a.form
    folder, shape = P.video_dir(WS, ident, side), FORM[(side, form)]
    video, warn = P.video_file(WS, ident, side, form), []
    if side == "lesson":
        warn = board_warnings(run("node", CHALK, folder, "full", shape, env={"WORKERS": str(os.cpu_count() or 2)}))
        if form == "long":
            run("node", CHALK, folder, "srt")
            keep(video.parent / f"{P.name(ident, side)}.en.srt")
    else:
        run(sys.executable, WS / "tools/render/podcast/render_video.py", folder, shape)
    dur = seconds(video)
    picture = WS / "episodes/scenario" / ident / "auto/preview" / f"{side}-{form}.jpg"
    sheet(video, picture, form, dur)
    keep(video, picture)
    write_note(ident, f"video-{side}-{form}", {"seconds": round(dur, 2), "mb": round(video.stat().st_size / 1e6), "warnings": warn})
    say(f"- {ident} {WHAT[side]} {WHAT[form]}: {clock(dur)}, {video.stat().st_size / 1e6:.0f} MB" + "".join(f"\n  - {w}" for w in warn))
    return 0


# ---------------------------------------------------------------- finish
def problems(ident: str, sides: tuple[str, ...] = SIDES) -> list[str]:
    """What makes a video unfit to post."""
    found = []
    for side in sides:
        mp3 = P.audio(WS, ident, side)
        if not mp3.is_file():
            found.append(f"thiếu {mp3.name}")
            continue
        voice_length = seconds(mp3)
        for form in P.FORMS:
            video = P.video_file(WS, ident, side, form)
            if not video.is_file():
                found.append(f"thiếu {video.name}")
                continue
            info = json.loads(run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", video, show=False))
            kinds = {s["codec_type"]: s for s in info["streams"]}
            if set(kinds) != {"video", "audio"} or (kinds["video"]["width"], kinds["video"]["height"]) != SIZE[form]:
                found.append(f"{video.name}: sai khổ hình hoặc thiếu tiếng")
            if abs(float(info["format"]["duration"]) - voice_length) > 0.5:
                found.append(f"{video.name} dài {info['format']['duration']} giây, tiếng dài {voice_length:.2f} giây")
    return found


def body(ident: str, title: str, branch: str, sides: tuple[str, ...] = SIDES) -> tuple[str, bool]:
    """The pull request's text, and whether something needs a careful look."""
    note = {n: json.loads(note_file(ident, n).read_text(encoding="utf-8")) for n in
            [f"voice-{s}" for s in sides] + [f"video-{s}-{f}" for s in sides for f in P.FORMS]}
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    out, look = [f"**{ident} — {title}**", "", "| Video | Dài | Nặng |", "|---|---|---|"], False
    for side in sides:
        for form in P.FORMS:
            v = note[f"video-{side}-{form}"]
            out.append(f"| {WHAT[side]} {WHAT[form]} | {clock(v['seconds'])} | {v['mb']} MB |")
    if len(sides) == 1:
        out += ["", f"Lượt này chỉ dựng {sides[0]}. {'Podcast' if sides[0] == 'lesson' else 'Lesson'} giữ nguyên, không đụng tới."]
    out += ["", f"Video nằm trong kho R2 riêng của kênh. Lấy về đúng thư mục trên Mac: `python3 working-space/tools/auto/stage2.py get {ident}`"]
    warned = [f"- {WHAT[s]} {WHAT[f]}: {w}" for s in sides for f in P.FORMS for w in note[f"video-{s}-{f}"]["warnings"]]
    if warned:
        look = True
        out += ["", "**Bảng phấn cần xem kỹ:**", *warned]
    for side in sides:
        v = note[f"voice-{side}"]
        wrong, rest = [o for o in v["listen"] if o["misread"]], [o for o in v["listen"] if not o["misread"]]
        def row(o):
            return f"- `{o['at']}` câu {o['line']}, {o['who']}: {o['text']}\n  - máy nghe thiếu: {', '.join(o['missed']) or '—'}; nghe thành: {', '.join(o['extra']) or '—'}" + (f"\n  - **đọc lặp:** {', '.join(o['twice'])}" if o.get("twice") else "")
        if wrong:
            look = True
            out += ["", f"**{WHAT[side]}: {len(wrong)} câu nghi đọc sai, nghe kỹ:**", *map(row, wrong)]
        if rest:
            out += ["", f"<details><summary>{WHAT[side]}: {len(rest)} chỗ máy nghe khác kịch bản, thường là tên riêng</summary>", "", *map(row, rest), "", "</details>"]
    if repo:
        out += ["", "**Xem nhanh:**"]
        for side in sides:
            for form in P.FORMS:
                out += ["", f"{WHAT[side]} {WHAT[form]}", f"![{side} {form}](https://raw.githubusercontent.com/{repo}/{branch}/working-space/episodes/scenario/{ident}/auto/preview/{side}-{form}.jpg)"]
    out += ["", "**Merge = duyệt giọng và video.** Câu nào đọc chưa ưng: chạy lại `stage-2-video` với ID này, ghi số câu vào ô `redo_podcast` hoặc `redo_lesson`. "
            + f"Giọng {' và '.join({'podcast': 'khách', 'lesson': 'lesson'}[s] for s in sides)} đọc lại sẽ y hệt, nên muốn khác thì phải sửa lời.", "", "🤖 Generated with [Claude Code](https://claude.com/claude-code)"]
    return "\n".join(out), look


def git(*args: str) -> str:
    done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, env=git_env())
    if done.returncode:
        raise SystemExit(f"git {args[0]} lỗi: {done.stderr[-400:]}")
    return done.stdout.strip()


def branch_of(ident: str, side: str) -> str:
    return f"auto/{ident}-{'video' if side == 'both' else side + '-video'}"


def paths_of(ident: str) -> list[str]:
    """What stage 2 may write in git."""
    return [f"working-space/{p}" for p in (f"episodes/scenario/{ident}", f"publish/media/{ident}", VOICES)]


def stash(a) -> int:
    """In a job that broke: put every new or changed file that belongs in git where the workflow collects them."""
    out = git("ls-files", "-z", "--modified", "--others", "--exclude-standard", "--", *paths_of(a.id))
    files = [ROOT / name for name in dict.fromkeys(filter(None, out.split("\0")))]
    keep(*[f for f in files if f.is_file() and f.suffix not in (".mp3", ".mp4", ".wav")])
    return 0


def rescue(a) -> int:
    """After a run broke: commit the text files that were collected to a branch of their own. The branch of the
    pull request is left alone, and nothing is stamped, because none of this is approved."""
    branch = f"{branch_of(a.id, a.side)}-partial"
    git("checkout", "-q", "-B", branch)
    there = [p for p in paths_of(a.id) if (ROOT / p).exists()]
    if there:
        git("add", "-A", "--ignore-removal", "--", *there, ":(exclude)*.mp3", ":(exclude)*.mp4", ":(exclude)*.wav")
    if not git("diff", "--cached", "--name-only"):
        say(f"{a.id}: không có file chữ nào dở dang để giữ.")
        return 0
    git("-c", f"user.name={BOT[0]}", "-c", f"user.email={BOT[1]}", "commit", "-q", "-m", f"{a.id}: phần dở của stage 2")
    if not a.no_remote:
        git("push", "-q", "--force", "origin", f"HEAD:refs/heads/{branch}")
        say(f"{a.id}: đã giữ file dở trên nhánh {branch}. Giọng và video đã xong nằm trên R2 trong _work/{a.id}/.")
    return 0


def finish(a) -> int:
    import select_episode
    sides = sides_of(a.side)
    ident, title, branch = a.id, select_episode.select(WS, a.id)["title"], branch_of(a.id, a.side)
    if found := problems(ident, sides):
        say(f"**{ident} chưa mở PR:** " + "; ".join(found))
        return 1
    cast(WS, ident, sides)
    for side in sides:   # these take effect when the pull request is merged, which is the approval
        for stage in ("audio", "video"):
            pair_status.record(WS, ident, side, stage)
    text, look = body(ident, title, branch, sides)
    heading = f"{'[NGHE KỸ] ' if look else ''}{ident}: {'video' if a.side == 'both' else 'video ' + a.side} ({title})"
    if a.no_remote:
        say(f"\n(không mở PR)\n{heading}\n\n{text}")
        return 0
    git("checkout", "-q", "-B", branch)
    git("add", "-A", "--", *paths_of(ident))
    git("-c", f"user.name={BOT[0]}", "-c", f"user.email={BOT[1]}", "commit", "-q", "-m", f"{ident}: audio và video")
    git("push", "-q", "--force", "origin", f"HEAD:refs/heads/{branch}")
    for side in sides:
        for form in P.FORMS:
            video = P.video_file(WS, ident, side, form)
            run("sh", R2, "put", video, f"{ident}/{video.name}", show=False)
    def gh(*args):
        return subprocess.run(["gh", *args], cwd=ROOT, capture_output=True, text=True)
    there = gh("pr", "list", "--head", branch, "--state", "open", "--json", "url", "--jq", ".[0].url").stdout.strip()
    done = gh("pr", "edit", there, "--title", heading, "--body", text) if there else gh("pr", "create", "--base", "main", "--head", branch, "--title", heading, "--body", text)
    if done.returncode:
        raise SystemExit(f"không mở được PR: {done.stderr[-300:]}")
    say(f"\nPR: {there or done.stdout.strip()}")
    subprocess.run(["git", "push", "-q", "origin", "--delete", f"{branch}-partial"], cwd=ROOT, capture_output=True, env=git_env())   # usually not there
    if subprocess.run(["sh", R2, "clean", f"{ident}/{os.environ['GITHUB_RUN_ID']}"], cwd=ROOT).returncode:
        say("- chưa dọn được file trung gian trên R2 (thư mục _work), video không bị ảnh hưởng")
    return 0


# ---------------------------------------------------------------- get
def on_r2(ident: str, side: str) -> list[Path]:
    """Where the videos of one side go, for those that are on R2."""
    found = []
    for to in (P.video_file(WS, ident, side, form) for form in P.FORMS):
        code = subprocess.run(["sh", R2, "exists", f"{ident}/{to.name}"]).returncode
        if code not in (0, 1):
            raise SystemExit("Không hỏi được R2: mất mạng, hoặc máy này chưa có khoá R2. Chưa chép gì.")
        found += [to] if code == 0 else []
    return found


def get(a) -> int:
    """Bring the videos of each ID to their folders. A side that was never made is left out; a different file that is there is not replaced."""
    waiting = []
    if wrong := [i for i in a.id if not P.ID.fullmatch(i)]:
        raise SystemExit(f"ID không đúng dạng: {', '.join(map(repr, wrong))}")
    with tempfile.TemporaryDirectory() as t:
        found = {(ident, side): on_r2(ident, side) for ident in a.id for side in SIDES}
        for ident in a.id:
            half = [s for s in SIDES if len(found[ident, s]) == 1]
            if half or not any(found[ident, s] for s in SIDES):
                raise SystemExit(f"{ident}: {'thiếu một video của ' + half[0] if half else 'không thấy video nào'} trên R2, stage 2 chưa chạy xong. Chưa chép gì.")
        for (ident, side), files in found.items():
            for to in files:
                print(f"tải {to.name}", flush=True)
                run("sh", R2, "get", f"{ident}/{to.name}", Path(t) / to.name, show=False)
                waiting.append((Path(t) / to.name, to))
        taken = [to for f, to in waiting if to.exists() and pair_status.digest(to) != pair_status.digest(f)]
        if taken and not a.force:
            raise SystemExit("Trên máy đang có file khác, chưa chép gì. Thêm --force để thay:\n" + "\n".join(f"  {p}" for p in taken))
        for f, to in waiting:
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), to)
            print(to)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prep")
    p.add_argument("--episode", default="", help="one ID, or several lessons with a space or a comma between them")
    p.add_argument("--side", choices=CHOICES, default="both")
    p.add_argument("--since", default="")
    p.add_argument("--redo", default="", help="line numbers to read again; one ID only")
    p.add_argument("--again", action="store_true")
    p = sub.add_parser("voice")
    p.add_argument("id")
    p.add_argument("side", choices=SIDES)
    p.add_argument("--redo", default="", help="line numbers to read again")
    p.add_argument("--take", type=int, default=1, help="another number gives another reading")
    p = sub.add_parser("render")
    p.add_argument("id")
    p.add_argument("side", choices=SIDES)
    p.add_argument("form", choices=P.FORMS)
    p = sub.add_parser("finish")
    p.add_argument("id")
    p.add_argument("--side", choices=CHOICES, default="both")
    p.add_argument("--no-remote", action="store_true")
    p = sub.add_parser("stash")
    p.add_argument("id")
    p = sub.add_parser("rescue")
    p.add_argument("id")
    p.add_argument("--side", choices=CHOICES, default="both")
    p.add_argument("--no-remote", action="store_true")
    p = sub.add_parser("get")
    p.add_argument("id", nargs="+")
    p.add_argument("--force", action="store_true")
    a = ap.parse_args()
    return {"prep": prep, "voice": voice, "render": render, "finish": finish, "stash": stash, "rescue": rescue, "get": get}[a.command](a)


if __name__ == "__main__":
    sys.exit(main())
