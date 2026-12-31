"""What must be true after a step. The workflow runs these; Claude does not grade itself.

    python3 working-space/tools/auto/checks.py write A1-02 --only lesson     the same check, by hand

`only` is "lesson" when the podcast is finished and only the lesson is made again.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import gate  # noqa: E402
import narron_paths as P  # noqa: E402
import select_episode  # noqa: E402
from status import pair_status  # noqa: E402

COACHING = "## Lời hướng dẫn của Narron cho lesson"   # what an NS lesson needs and no source prints
TURN = re.compile(r"^(?:[A-Z][\w .'-]*: \S.*|\[pause \d+(?:\.\d+)?\])$")
NOT_NARRON = re.compile(r"\b(I['’]m|I am|my name is|my name['’]s|this is) Narron\b", re.I)


class NotMet(Exception):
    pass


def sides(only: str) -> tuple[str, ...]:
    return (only,) if only else ("podcast", "lesson")


def need(ok, message: str) -> None:
    if not ok:
        raise NotMet(message)


def tool(ws: Path, *args: str) -> str:
    done = subprocess.run(args, cwd=ws, capture_output=True, text=True, timeout=900)
    need(done.returncode == 0, f"{Path(args[1]).name}: {(done.stderr or done.stdout)[-600:]}")
    return done.stdout


def pair(ws: Path, ident: str) -> dict:
    return json.loads(tool(ws, sys.executable, str(ws / "tools/status/pair_status.py"), ident, "--json"))[0]


def spec(ws, ident, only="", allowed=("Rồi", "Reviewed")):
    path = ws / "episodes/scenario" / ident / "spec.md"
    need(path.is_file(), "chưa có spec.md")
    if ident.startswith("NS"):
        need(COACHING in path.read_text(encoding="utf-8"), f"spec.md chưa có mục '{COACHING}'")
    else:
        problems = pair_status.check_map(pair_status.lesson_map(path))
        need(not problems, "; ".join(problems))
    status = select_episode.select(ws, ident)["status"]
    need(status in allowed, f"hàng planning đang là {status!r}, cần {' hoặc '.join(allowed)}")


def spec_review(ws, ident, only=""):
    spec(ws, ident, only, ("Reviewed",))


def scripts(ws, ident, only=""):
    for side in sides(only):
        path = P.script(ws, ident, side)
        need(path.is_file(), f"chưa có {path.name}")
        bad = [n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if line.strip() and not TURN.match(line.strip())]
        need(not bad, f"{path.name}: dòng {bad[:8]} không phải 'Tên: [tag] lời' hay '[pause N]'")
        others = [n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if side == "lesson" and line.strip() and not line.startswith(("Teacher: ", "[pause "))]
        need(not others, f"{path.name}: dòng {others[:8]} không mở bằng 'Teacher: '. Lesson chỉ có một người nói, tên là Teacher")
        claims = [n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if side == "lesson" and NOT_NARRON.search(line)]
        need(not claims, f"{path.name}: dòng {claims} xưng là Narron, mà lesson do giọng khác đọc. Bỏ câu đó, ở cả lesson.md")
    now = pair(ws, ident)
    for side in sides(only):
        need(now[side]["write"]["state"] == "co", f"{side}: phần viết {now[side]['write']}")
    need(now["link"]["state"] == "dat", f"liên kết podcast và lesson: {now['link']['problems']}")


def strip(ws, ident):
    """The podcast's lesson.json: the cast, the cuts and the strip at the top fit the script."""
    home = P.video_dir(ws, ident, "podcast")
    need((home / "lesson.json").is_file(), "chưa có lesson.json")
    probe = ("import json,sys;sys.path.insert(0,'tools/render/podcast');import render_video as r;"
             "said=r.spoken_lines(open(sys.argv[2],encoding='utf-8').read());lesson=json.load(open(sys.argv[1],encoding='utf-8'));"
             "r.check_lesson(lesson,said);bad=r.check_strip(lesson,said);sys.exit('; '.join(bad)) if bad else None")
    tool(ws, sys.executable, "-c", probe, str(home / "lesson.json"), str(P.script(ws, ident, "podcast")))


def visuals(ws, ident, only=""):
    if not only:
        strip(ws, ident)
    board = P.video_dir(ws, ident, "lesson")
    for name in ("board.json", "thumb.json"):
        need((board / name).is_file(), f"chưa có {name}")
    estimate(ws, ident)   # Claude must not have moved a word to make the board fit
    done = subprocess.run(["node", "tools/render/chalk/render.mjs", str(board), "check"], cwd=ws, capture_output=True, text=True, timeout=900)
    if done.returncode:
        need(False, "bảng phấn chưa đạt. " + board_faults(done.stdout + "\n" + done.stderr))


BOARD_HINTS = {
    "early": "có chữ hiện trước lời: đổi `from` sang từ được nói",
    "subtitles over chalk": "hình hay chữ nằm dưới phụ đề: chọn slot cao hơn",
    "chalk on chalk": "chữ hay hình đè lên nhau: đổi slot, hoặc lau cái cũ trước; chữ viết `over` rộng hơn chữ cũ thì lau cả câu rồi viết lại",
    "wiped too soon": "viết xong chưa đứng đủ 1 giây đã bị lau [chỗ lau, chữ, số giây]: lau ở đầu câu sau (`N:^`, chỗ đó giọng tự nghỉ thêm), hoặc ở một từ muộn hơn trong câu",
    "board empty": "bảng trống từ 3 giây trở lên, từ chữ nào tới chữ nào: viết hay vẽ sớm hơn, hoặc lau ở một từ muộn hơn",
}


def board_faults(said: str) -> str:
    """The lines of `render.mjs check` that name a mistake, each with what to do about it."""
    found, form = [], ""
    for line in said.splitlines():
        if line.startswith("--- "):
            form = line[4:]
        name = next((k for k in BOARD_HINTS if line.startswith(k)), None)
        if name and not re.match(r"early 0\b|.*: none$", line):
            found.append(f"[{form}] {line[:500]} ({BOARD_HINTS[name]})")
        elif line.startswith(("board.json:", "  ")) or "error" in line.lower():
            found.append(f"[{form}] {line.strip()[:300]}")
    return "\n".join(found) or said[-600:]


def titles(ws, ident, side) -> tuple[str, str]:
    """The title pair.md gives this side, with the prefix of the channel, and the one in its upload sheet."""
    head = side.capitalize()
    text = (ws / "episodes/scenario" / ident / "pair.md").read_text(encoding="utf-8")
    row = re.search(rf"^## Tiêu đề\n(?:(?!^## ).*\n)*?\|\s*{head}\b[^|]*\|(.*)\|\s*$", text, re.M)
    sheet = re.search(r"^## Tiêu đề.*?```\w*\n(.+?)\n```", (P.publish_dir(ws, ident, side, "long") / "upload.md").read_text(encoding="utf-8"), re.M | re.S)
    parts = [part.strip() for part in row[1].split("\\|")] if row else []
    return " | ".join([ident, head, *parts[:2]]), sheet[1].strip() if sheet else ""


def pack(ws, ident, only=""):
    now = pair(ws, ident)
    for side in sides(only):
        need(now[side]["publish"]["state"] == "co", f"{side}: gói đăng {now[side]['publish']}")
        want, got = titles(ws, ident, side)
        need(want == got, f"{side}: tiêu đề trong upload.md là «{got}», còn pair.md cho «{want}». Gói đăng phải làm theo kịch bản mới")


def estimate(ws: Path, ident: str) -> None:
    out = P.video_dir(ws, ident, "lesson") / "words.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    tool(ws, sys.executable, str(ws / "tools/align/estimate_words.py"), str(P.script(ws, ident, "lesson")), str(out))


def report(name: str):
    def check(ws, ident, only=""):
        path = ws / "episodes/scenario" / ident / "auto" / name
        need(path.is_file(), f"chưa có {name}")
        try:
            return gate.verdict(path) | ({"podcast": "pass"} if only else {})   # a finished podcast is not graded again
        except ValueError as exc:
            raise NotMet(str(exc)) from exc
    return check


def counted(ws, ident, only=""):
    try:
        return gate.faults(gate.newest(ws / "episodes/scenario" / ident / "reviews"))
    except ValueError as exc:
        raise NotMet(str(exc)) from exc


CHECKS = {
    "spec": spec, "spec-review": spec_review, "write": scripts, "review": report("review.md"), "review-fix": scripts,
    "listen": counted, "apply": scripts, "recheck": counted, "final-check": report("final-check.md"), "final-fix": scripts,
    "visuals": visuals, "pack": pack,
}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=CHECKS)
    ap.add_argument("id")
    ap.add_argument("--only", default="", choices=["", "lesson"])
    a = ap.parse_args()
    try:
        if a.step == "visuals":
            estimate(P.WORKSPACE, a.id)
        found = CHECKS[a.step](P.WORKSPACE, a.id, a.only)
    except NotMet as exc:
        raise SystemExit(f"chưa đạt: {exc}") from None
    print("đạt" + (f" {found}" if found else ""))
