#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Set one planning.md research cell to Reviewed.

The lesson ID comes from the spec filename. The file's first heading must
contain that same ID. Exactly one table row may have that ID in the ID
column. Any other outcome writes nothing.

Stdout is one JSON object. Exit 0 on success, 1 when the mark is refused, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# narron_paths is found from the repo root, so this works from every skill copy.
for _folder in Path(__file__).resolve().parents:
    for _space in ("working_space", "working-space"):
        if (_folder / _space / "tools" / "narron_paths.py").is_file():
            sys.path.insert(0, str(_folder / _space / "tools"))
import narron_paths as P  # noqa: E402

ID_RE = re.compile(r"^(?:A1|A2|B1|B2|C1|C2|NS)-\d{2}$")
ID_TOKEN = re.compile(r"(?:A1|A2|B1|B2|C1|C2|NS)-\d{2}")
RESEARCH = "Đã tạo research chưa"
REVIEWED = "Reviewed"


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
            "body_start": body_start,
            "body_end": body_end,
            "header": header,
        })
        index = body_end
    return found


def lesson_id_from_spec(spec: Path) -> tuple[str, str]:
    lesson_id = P.spec_id(spec)
    if not ID_RE.fullmatch(lesson_id):
        return "", f"Tên file không phải ID bài: {spec.name}"
    text = spec.read_text(encoding="utf-8")
    heading = ""
    for line in text.splitlines():
        if line.startswith("#"):
            heading = line
            break
    if not heading:
        return "", "File không có tiêu đề"
    found = ID_TOKEN.findall(heading)
    if found != [lesson_id]:
        return "", f"Tiêu đề không khớp tên file {lesson_id}: {heading}"
    return lesson_id, ""


def matching_rows(lines: list[str], lesson_id: str) -> list[tuple[dict, int, list[str]]]:
    matches = []
    for table in tables(lines):
        header = table["header"]
        if "ID" not in header or RESEARCH not in header:
            continue
        id_at = header.index("ID")
        for line_no in range(table["body_start"], table["body_end"]):
            row = cells(lines[line_no])
            if len(row) > id_at and row[id_at] == lesson_id:
                matches.append((table, line_no, row))
    return matches


def courses_dir(project_root: Path) -> Path:
    return P.courses(P.workspace(project_root))


def planning_files(project_root: Path) -> list[Path]:
    return P.plannings(P.workspace(project_root))


def mark(project_root: Path, spec: Path, dry_run: bool) -> dict:
    spec = spec.resolve()
    lesson_id, error = lesson_id_from_spec(spec)
    if error:
        return {"ok": False, "error": error}
    courses = courses_dir(project_root)
    if not courses.is_dir():
        return {"ok": False, "id": lesson_id, "error": f"Không thấy {courses}"}
    found = []
    cached: dict[Path, tuple[str, list[str]]] = {}
    for plan in planning_files(project_root):
        original = plan.read_text(encoding="utf-8")
        lines = original.splitlines()
        matches = matching_rows(lines, lesson_id)
        if not matches:
            continue
        cached[plan] = (original, lines)
        for match in matches:
            found.append((plan, match))
    if len(found) != 1:
        return {
            "ok": False,
            "id": lesson_id,
            "matches": len(found),
            "error": f"Cần đúng một hàng ID {lesson_id}, thấy {len(found)}",
        }
    plan, (table, line_no, row) = found[0]
    original, lines = cached[plan]
    header = table["header"]
    research_at = header.index(RESEARCH)
    while len(row) < len(header):
        row.append("")
    previous = row[research_at]
    row[research_at] = REVIEWED
    lines[line_no] = join(row)
    updated = "\n".join(lines) + "\n"
    if not dry_run and updated != original:
        plan.write_text(updated, encoding="utf-8")
        written = plan.read_text(encoding="utf-8").splitlines()
        if written[line_no] != lines[line_no]:
            return {"ok": False, "id": lesson_id, "error": "Ô đã ghi không khớp lúc đọc lại"}
        if [line for i, line in enumerate(written) if i != line_no] != [
            line for i, line in enumerate(lines) if i != line_no
        ]:
            return {"ok": False, "id": lesson_id, "error": "Một hàng khác bị đổi"}
    return {
        "ok": True,
        "id": lesson_id,
        "line": line_no + 1,
        "previous": previous,
        "research": REVIEWED,
        "dry_run": dry_run,
        "planning": str(plan),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if not args.spec.is_file():
        payload = {"ok": False, "error": f"Không thấy {args.spec}"}
        sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
        return 2
    payload = mark(args.project_root.resolve(), args.spec, args.dry_run)
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    return 0 if payload.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
