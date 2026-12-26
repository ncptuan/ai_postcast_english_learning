"""Stands in for run_step.run in a dry run: each step copies the finished episode A2-03 under the new ID.

FAKE_COUNTS="2/5 0/1 0/7 0/0"  Gãy/Cứng given by each hearing and rescore, in order (this is the default)
FAKE_FAIL="visuals:quota"      make one step fail that way
FAKE_BREAK="write"             leave this step's result broken the first time, to see the repair

With only="lesson" the ID has to be a finished one that passes the checks, such as A2-03: nothing is copied, the lesson gets one
more word, and every step also touches the podcast, which stage 1 has to put back.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import gate
from run_step import STEPS, StepFailed, prompt

MODEL = "A2-03"   # the first ID with a lesson map and a podcast strip, which the checks ask for
_seen: dict[str, int] = {}


def _copy(ws: Path, ident: str, *paths: str) -> None:
    for rel in paths:
        src = ws / rel.replace("{ID}", MODEL)
        for f in [src] if src.is_file() else [p for p in src.rglob("*") if p.is_file() and p.suffix in (".md", ".txt", ".json", ".jpg") and "out" not in p.parts]:
            to = ws / str(f.relative_to(ws)).replace(MODEL, ident)
            to.parent.mkdir(parents=True, exist_ok=True)
            if f.suffix == ".jpg":
                shutil.copy(f, to)
            else:
                to.write_text(f.read_text(encoding="utf-8").replace(MODEL, ident), encoding="utf-8")


def _status(ws: Path, ident: str, value: str) -> None:
    for plan in (ws / "channel_planning/courses").glob("*/planning.md"):
        text = plan.read_text(encoding="utf-8")
        new = re.sub(rf"^(\| {ident} \|.*?\| )(?:Chưa|Rồi|Reviewed)( \|)", rf"\g<1>{value}\g<2>", text, flags=re.M)
        if new != text:
            plan.write_text(new, encoding="utf-8")


def _report(ep: Path, step: str) -> None:
    (ep / "auto").mkdir(exist_ok=True)
    first = _seen[step] == 1
    (ep / f"auto/{step}.md").write_text(f"<!-- narron-check: podcast={'fail' if first else 'pass'} lesson=pass link=pass changes={2 if first else 0} -->\nfake\n", encoding="utf-8")


def again(ep: Path, step: str, ident: str) -> None:
    """The lesson of a finished ID, made again."""
    for rel in (f"script/{ident}.txt", "podcast/scenario.md"):
        with open(ep / rel, "a", encoding="utf-8") as f:
            f.write("Narron: A step must not touch the podcast.\n")
    if step in ("write", "review-fix"):
        for rel in (f"script/{ident}-lesson.txt", "lesson.md"):
            text = (ep / rel).read_text(encoding="utf-8")
            assert "See you there." in text
            (ep / rel).write_text(text.replace("See you there.", "See you there. Bye."), encoding="utf-8")


def run(root, step, ident, claude, transcript, review="", note="", only="") -> dict:
    assert only or ident != MODEL
    prompt(step, ident, review, note, only)
    _seen[step] = _seen.get(step, 0) + 1
    fail, _, kind = os.environ.get("FAKE_FAIL", "").partition(":")
    if fail == step:
        raise StepFailed(kind or "other", "lỗi giả")
    ws, ep = root / "working-space", root / "working-space/episodes/scenario" / ident
    scenario = "episodes/scenario/{ID}/"
    if only:
        again(ep, step, ident)
        if step in ("review", "final-check"):
            _report(ep, step)
        return {"turns": 0, "secs": 0, "denied": []}
    if step == "spec":
        _copy(ws, ident, scenario + "spec.md")
        _status(ws, ident, "Rồi")
    elif step == "spec-review":
        _status(ws, ident, "Reviewed")
    elif step == "write":
        _copy(ws, ident, scenario + "pair.md", scenario + "lesson.md", scenario + "podcast", scenario + "script")
        if os.environ.get("FAKE_BREAK") == step and _seen[step] == 1:
            (ep / f"script/{ident}.txt").write_text("no speaker here\n", encoding="utf-8")
    elif step in ("review", "final-check"):
        _report(ep, step)
    elif step in ("listen", "recheck"):
        reviews = ep / "reviews"
        reviews.mkdir(exist_ok=True)
        n = json.loads((ep / "auto/stage1.json").read_text())["done"] if (ep / "auto/stage1.json").is_file() else None
        n = sum("score" in v for v in n.values()) if n is not None else 2   # no state file: the fresh hearing
        counts = os.environ.get("FAKE_COUNTS", "2/5 0/1 0/7 0/0").split()
        gay, cung = counts[min(n, len(counts) - 1)].split("/")
        last = re.search(r"-v(\d+)", gate.newest(reviews).name) if step == "recheck" else None
        name = "review.md" if step == "listen" else f"review-v{int(last[1]) + 1 if last else 2}.md"
        (reviews / name).write_text(f"<!-- narron-gate: gay={gay} cung={cung} -->\nfake\n", encoding="utf-8")
    elif step == "final-fix":
        with open(ep / f"script/{ident}.txt", "a", encoding="utf-8") as f:
            f.write("Narron: One more line.\n")
    elif step == "visuals":
        _copy(ws, ident, scenario + "video/{ID}/lesson.json", scenario + "video/{ID}-lesson/board.json", scenario + "video/{ID}-lesson/thumb.json")
        (ws / "tools/stray.txt").write_text("a step must not leave this\n")
    elif step == "pack":
        _copy(ws, ident, "publish/media/{ID}")
    return {"turns": 0, "secs": 0, "denied": []}
