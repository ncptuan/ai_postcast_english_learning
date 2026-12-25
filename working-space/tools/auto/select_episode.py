"""Pick the next ID to write: the first row still marked Chưa, in the order of auto-workflow.config.json."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import narron_paths as P  # noqa: E402

STATUS = "Đã tạo research chưa"


class NothingToDo(Exception):
    pass


def rows(planning: Path) -> list[dict]:
    """Every episode row of a planning.md, in order."""
    found, header = [], []
    for line in planning.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            header = []
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if "ID" in cells and STATUS in cells:
            header = cells
        elif header and P.ID.fullmatch(cells[header.index("ID")]) and len(cells) > header.index(STATUS):
            found.append({"id": cells[header.index("ID")], "title": cells[header.index("Tập")], "status": cells[header.index(STATUS)]})
    return found


def config(ws: Path) -> dict:
    return json.loads((ws / "channel_planning" / "auto-workflow.config.json").read_text(encoding="utf-8"))


def select(ws: Path, wanted: str = "") -> dict:
    """The row of `wanted`, whatever its status, or the next one in the queue."""
    if wanted:
        if not P.ID.fullmatch(wanted):
            raise SystemExit(f"ID không đúng dạng: {wanted!r}")
        hits = [r for plan in P.plannings(ws) for r in rows(plan) if r["id"] == wanted]
        if len(hits) != 1:
            raise SystemExit(f"{wanted}: có {len(hits)} hàng trong các bảng planning, cần đúng 1")
        return hits[0]
    for item in config(ws)["queue"]:
        for row in rows(P.courses(ws) / item["course"] / "planning.md"):
            if row["id"].startswith(item.get("ids", "")) and row["status"] == "Chưa":
                return row
    raise NothingToDo("Hết ID ở trạng thái Chưa trong hàng đợi. Thêm khoá vào auto-workflow.config.json hoặc chạy tay với episode_id.")


if __name__ == "__main__":
    print(json.dumps(select(P.WORKSPACE, sys.argv[1] if len(sys.argv) > 1 else ""), ensure_ascii=False))
