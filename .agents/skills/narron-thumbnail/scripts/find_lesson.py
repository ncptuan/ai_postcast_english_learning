#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Find one Narron lesson by ID and print the paths a thumbnail run needs."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# narron_paths is found from the repo root, so this works from every skill copy.
for _folder in Path(__file__).resolve().parents:
    for _space in ("working_space", "working-space"):
        if (_folder / _space / "tools" / "narron_paths.py").is_file():
            sys.path.insert(0, str(_folder / _space / "tools"))
import narron_paths as P  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("lesson_id")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()

    ws = P.workspace(Path(args.project_root))
    lessons = P.specs(ws, args.lesson_id)
    shop = P.publish_dir(ws, "youtube", args.lesson_id, "podcast")
    if len(lessons) != 1:
        sys.stdout.write(
            json.dumps(
                {"id": args.lesson_id, "found": [str(path) for path in lessons]},
                ensure_ascii=False,
                indent=2,
            )
            + "\n"
        )
        return 1

    lesson = lessons[0]
    course = P.spec_course(lesson)
    conv = P.podcast_dir(ws, course, args.lesson_id)
    scenario = conv / "scenario.md"
    guest = conv / "guest_into.md"
    payload = {
        "id": args.lesson_id,
        "course": course,
        "lesson": str(lesson),
        "scenario": str(scenario) if scenario.is_file() else None,
        "guest": str(guest) if guest.is_file() else None,
        "thumbnail": str(shop / "wide.jpg"),
        "thumbnail_short": str(shop / "short.jpg"),
        "upload": str(shop / "upload.md"),
        "tiktok": str(P.publish_dir(ws, "tiktok", args.lesson_id, "podcast") / "caption.md"),
        "facebook": str(P.publish_dir(ws, "facebook", args.lesson_id, "podcast") / "post.md"),
    }
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    if not guest.is_file():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
