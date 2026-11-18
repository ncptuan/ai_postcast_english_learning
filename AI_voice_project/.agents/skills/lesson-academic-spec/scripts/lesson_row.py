#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Read or mark one episode row in planning.md.

show prints the row, the other rows in its level, and whether the spec file
exists. mark sets that row to Rồi and writes the Chi tiết link. It adds the
Chi tiết column to that level's table when the column is missing.

Stdout is one JSON object. Diagnostics go to stderr.
Exit 0 on success, 1 when the ID is missing or the spec file is missing, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"^(?:A1|A2|B1|B2|C1|C2|NS)-\d{2}$")
RESEARCH = "Đã tạo research chưa"
DETAIL = "Chi tiết"
# Path C2 giữ tên thư mục cũ. Khoá khác dùng tên thư mục khoá, không ghi vào beginning_to_c2.
SPEC_DIR = {
    "english-learning-path-c2": "beginning_to_c2",
}


def cells(line: str) -> list[str]:
    parts = line.strip().split("|")
    if parts and parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return [part.strip() for part in parts]


def join(row: list[str]) -> str:
    return "| " + " | ".join(row) + " |"


def is_separator(row: list[str]) -> bool:
    return bool(row) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in row)


def courses_dir(project_root: Path) -> Path:
    return project_root / "working_space" / "courses"


def planning_files(project_root: Path) -> list[Path]:
    root = courses_dir(project_root)
    if not root.is_dir():
        return []
    return sorted(path for path in root.glob("*/planning.md") if path.is_file())


def spec_dir(course: str) -> str:
    return SPEC_DIR.get(course, course)


def spec_path(project_root: Path, lesson_id: str, course: str) -> Path:
    return project_root / "working_space" / "lesson_plan" / spec_dir(course) / f"{lesson_id}.md"


def detail_href(plan: Path, project_root: Path, lesson_id: str) -> str:
    spec = spec_path(project_root, lesson_id, plan.parent.name)
    return Path(os.path.relpath(spec, plan.parent)).as_posix()


def locate_plan(project_root: Path, lesson_id: str) -> tuple[Path | None, list[str], str]:
    root = courses_dir(project_root)
    if not root.is_dir():
        return None, [], f"Không thấy {root}"
    hits: list[tuple[Path, list[str]]] = []
    for path in planning_files(project_root):
        lines = path.read_text(encoding="utf-8").splitlines()
        if find_row(lines, lesson_id) is not None:
            hits.append((path, lines))
    if len(hits) == 1:
        path, lines = hits[0]
        return path, lines, ""
    if not hits:
        return None, [], "ID không có trong planning.md"
    names = ", ".join(path.parent.name for path, _lines in hits)
    return None, [], f"ID {lesson_id} có ở nhiều khoá: {names}"


def tables(lines: list[str]) -> list[dict]:
    found = []
    index = 0
    while index < len(lines) - 1:
        if not lines[index].strip().startswith("|"):
            index += 1
            continue
        header = cells(lines[index])
        separator = cells(lines[index + 1])
        if not header or not is_separator(separator):
            index += 1
            continue
        body_start = index + 2
        body_end = body_start
        while body_end < len(lines) and lines[body_end].strip().startswith("|"):
            body_end += 1
        found.append({
            "header_line": index,
            "separator_line": index + 1,
            "body_start": body_start,
            "body_end": body_end,
            "header": header,
        })
        index = body_end
    return found


def row_dict(header: list[str], row: list[str]) -> dict[str, str]:
    padded = row + [""] * (len(header) - len(row))
    return {header[i]: padded[i] for i in range(len(header))}


def find_row(lines: list[str], lesson_id: str) -> tuple[dict, int, list[str]] | None:
    for table in tables(lines):
        header = table["header"]
        if "ID" not in header:
            continue
        id_at = header.index("ID")
        for line_no in range(table["body_start"], table["body_end"]):
            row = cells(lines[line_no])
            if len(row) > id_at and row[id_at] == lesson_id:
                return table, line_no, row
    return None


def theme_key(theme: str) -> str:
    return theme.split(",")[0].strip()


def show_payload(project_root: Path, lesson_id: str) -> dict:
    path, lines, error = locate_plan(project_root, lesson_id)
    if error:
        return {"ok": False, "id": lesson_id, "error": error}
    found = find_row(lines, lesson_id)
    if path is None or found is None:
        return {"ok": False, "id": lesson_id, "error": "ID không có trong planning.md"}
    table, line_no, row = found
    header = table["header"]
    current = row_dict(header, row)
    id_at = header.index("ID")
    neighbors = []
    for other_no in range(table["body_start"], table["body_end"]):
        other = cells(lines[other_no])
        if len(other) <= id_at or not ID_RE.fullmatch(other[id_at]):
            continue
        item = row_dict(header, other)
        neighbors.append({
            "id": item.get("ID", ""),
            "title": item.get("Tập", ""),
            "axis": item.get("Trục", ""),
            "material": item.get("Chất liệu trong cùng lần dừng", ""),
            "theme": item.get("Chủ đề từ, mỗi tập 2–3 từ", ""),
            "listen_or_write": item.get("Nghe hoặc viết trong chuyện", ""),
            "research": item.get(RESEARCH, ""),
        })
    key = theme_key(current.get("Chủ đề từ, mỗi tập 2–3 từ", ""))
    same_theme = [
        {"id": item["id"], "theme": item["theme"]}
        for item in neighbors
        if item["id"] != lesson_id and key and theme_key(item["theme"]) == key
    ]
    spec = spec_path(project_root, lesson_id, path.parent.name)
    return {
        "ok": True,
        "id": lesson_id,
        "planning": str(path),
        "line": line_no + 1,
        "row": current,
        "research": current.get(RESEARCH, ""),
        "detail": current.get(DETAIL, ""),
        "same_theme": same_theme,
        "level_rows": neighbors,
        "spec_path": str(spec),
        "spec_exists": spec.is_file(),
        "detail_href": detail_href(path, project_root, lesson_id),
    }


def mark(project_root: Path, lesson_id: str, dry_run: bool) -> dict:
    path, lines, error = locate_plan(project_root, lesson_id)
    if error or path is None:
        return {"ok": False, "id": lesson_id, "error": error or "ID không có trong planning.md"}
    spec = spec_path(project_root, lesson_id, path.parent.name)
    if not spec.is_file():
        return {
            "ok": False,
            "id": lesson_id,
            "error": f"Chưa có file đặc tả: {spec}",
        }
    found = find_row(lines, lesson_id)
    if found is None:
        return {"ok": False, "id": lesson_id, "error": "ID không có trong planning.md"}
    table, line_no, row = found
    header = list(table["header"])
    if RESEARCH not in header:
        return {
            "ok": False,
            "id": lesson_id,
            "error": f"Bảng không có cột {RESEARCH}",
        }
    added_column = DETAIL not in header
    if added_column:
        header.append(DETAIL)
        separator = cells(lines[table["separator_line"]])
        separator.append("---")
        lines[table["header_line"]] = join(header)
        lines[table["separator_line"]] = join(separator)
        for other_no in range(table["body_start"], table["body_end"]):
            other = cells(lines[other_no])
            other.append("")
            lines[other_no] = join(other)
        row = cells(lines[line_no])
    research_at = header.index(RESEARCH)
    detail_at = header.index(DETAIL)
    while len(row) < len(header):
        row.append("")
    row[research_at] = "Rồi"
    row[detail_at] = f"[{lesson_id}]({detail_href(path, project_root, lesson_id)})"
    lines[line_no] = join(row)
    if not dry_run:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "ok": True,
        "id": lesson_id,
        "dry_run": dry_run,
        "added_detail_column": added_column,
        "planning": str(path),
        "line": line_no + 1,
        "research": "Rồi",
        "detail": row[detail_at],
    }


def emit(payload: dict, fail_code: int) -> int:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    if payload.get("ok"):
        return 0
    print(payload.get("error", "failed"), file=sys.stderr)
    return fail_code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("show", "mark"))
    parser.add_argument("lesson_id")
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    lesson_id = args.lesson_id.strip()
    if not ID_RE.fullmatch(lesson_id):
        return emit({"ok": False, "id": lesson_id, "error": "ID phải có dạng A1-01 hoặc NS-01"}, 2)
    root = args.project_root.resolve()
    courses = courses_dir(root)
    if not courses.is_dir():
        return emit({"ok": False, "id": lesson_id, "error": f"Không thấy {courses}"}, 2)
    if args.command == "show":
        payload = show_payload(root, lesson_id)
        return emit(payload, 1)
    payload = mark(root, lesson_id, args.dry_run)
    return emit(payload, 1)


if __name__ == "__main__":
    sys.exit(main())
