"""What must be true after a step. The workflow runs these; Claude does not grade itself."""

from __future__ import annotations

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

TURN = re.compile(r"^(?:[A-Z][\w .'-]*: \S.*|\[pause \d+(?:\.\d+)?\])$")


class NotMet(Exception):
    pass


def need(ok, message: str) -> None:
    if not ok:
        raise NotMet(message)


def tool(ws: Path, *args: str) -> str:
    done = subprocess.run(args, cwd=ws, capture_output=True, text=True, timeout=900)
    need(done.returncode == 0, f"{Path(args[1]).name}: {(done.stderr or done.stdout)[-600:]}")
    return done.stdout


def pair(ws: Path, ident: str) -> dict:
    return json.loads(tool(ws, sys.executable, str(ws / "tools/status/pair_status.py"), ident, "--json"))[0]


def spec(ws, ident, allowed=("Rồi", "Reviewed")):
    path = ws / "episodes/scenario" / ident / "spec.md"
    need(path.is_file(), "chưa có spec.md")
    if not ident.startswith("NS"):
        problems = pair_status.check_map(pair_status.lesson_map(path))
        need(not problems, "; ".join(problems))
    status = select_episode.select(ws, ident)["status"]
    need(status in allowed, f"hàng planning đang là {status!r}, cần {' hoặc '.join(allowed)}")


def spec_review(ws, ident):
    spec(ws, ident, ("Reviewed",))


def scripts(ws, ident):
    for side in ("podcast", "lesson"):
        path = P.script(ws, ident, side)
        need(path.is_file(), f"chưa có {path.name}")
        bad = [n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if line.strip() and not TURN.match(line.strip())]
        need(not bad, f"{path.name}: dòng {bad[:8]} không phải 'Tên: [tag] lời' hay '[pause N]'")
    now = pair(ws, ident)
    for side in ("podcast", "lesson"):
        need(now[side]["write"]["state"] == "co", f"{side}: phần viết {now[side]['write']}")
    need(now["link"]["state"] == "dat", f"liên kết podcast và lesson: {now['link']['problems']}")


def visuals(ws, ident):
    home = P.video_dir(ws, ident, "podcast")
    need((home / "lesson.json").is_file(), "chưa có lesson.json")
    probe = ("import json,sys;sys.path.insert(0,'tools/render/podcast');import render_video as r;"
             "said=r.spoken_lines(open(sys.argv[2],encoding='utf-8').read());lesson=json.load(open(sys.argv[1],encoding='utf-8'));"
             "r.check_lesson(lesson,said);bad=r.check_strip(lesson,said);sys.exit('; '.join(bad)) if bad else None")
    tool(ws, sys.executable, "-c", probe, str(home / "lesson.json"), str(P.script(ws, ident, "podcast")))
    board = P.video_dir(ws, ident, "lesson")
    for name in ("board.json", "thumb.json"):
        need((board / name).is_file(), f"chưa có {name}")
    estimate(ws, ident)   # Claude must not have moved a word to make the board fit
    for form in ("vertical", "landscape"):
        said = tool(ws, "node", "tools/render/chalk/render.mjs", str(board), "stills", form, "2")
        need(re.search(r"^early 0\b", said, re.M), f"bảng {form}: có chữ hiện trước lời: {said[:300]}")
        need("subtitles over chalk: none" in said, f"bảng {form}: hình đè lên phụ đề: {said[-400:]}")
        need("chalk on chalk: none" in said, f"bảng {form}: chữ hay hình đè lên nhau: {said[-400:]}")
    tool(ws, "node", "tools/render/chalk/render.mjs", str(board), "speeds")   # the voice comes later and reads at its own pace


def pack(ws, ident):
    now = pair(ws, ident)
    for side in ("podcast", "lesson"):
        need(now[side]["publish"]["state"] == "co", f"{side}: gói đăng {now[side]['publish']}")


def estimate(ws: Path, ident: str) -> None:
    out = P.video_dir(ws, ident, "lesson") / "words.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    tool(ws, sys.executable, str(ws / "tools/align/estimate_words.py"), str(P.script(ws, ident, "lesson")), str(out))


def report(name: str):
    def check(ws, ident):
        path = ws / "episodes/scenario" / ident / "auto" / name
        need(path.is_file(), f"chưa có {name}")
        try:
            return gate.verdict(path)
        except ValueError as exc:
            raise NotMet(str(exc)) from exc
    return check


def counted(ws, ident):
    try:
        return gate.faults(gate.newest(ws / "episodes/scenario" / ident / "reviews"))
    except ValueError as exc:
        raise NotMet(str(exc)) from exc


CHECKS = {
    "spec": spec, "spec-review": spec_review, "write": scripts, "review": report("review.md"), "review-fix": scripts,
    "listen": counted, "apply": scripts, "recheck": counted, "final-check": report("final-check.md"), "final-fix": scripts,
    "visuals": visuals, "pack": pack,
}
