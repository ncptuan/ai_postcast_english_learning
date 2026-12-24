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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("lesson_id")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()

    plan = Path(args.project_root) / "working_space" / "lesson_plan"
    lessons = [
        path
        for path in plan.glob(f"*/{args.lesson_id}.md")
        if path.parent.name != "conversations"
    ]
    episode = (
        Path(args.project_root)
        / "working_space"
        / "chanel_management"
        / "youtube"
        / args.lesson_id
    )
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
    conv = lesson.parent / "conversations" / args.lesson_id
    scenario = conv / "scenario.md"
    guest = conv / "guest_into.md"
    payload = {
        "id": args.lesson_id,
        "course": lesson.parent.name,
        "lesson": str(lesson),
        "scenario": str(scenario) if scenario.is_file() else None,
        "guest": str(guest) if guest.is_file() else None,
        "thumbnail": str(episode / "wide.jpg"),
        "thumbnail_short": str(episode / "short.jpg"),
        "upload": str(episode / "upload.md"),
        "tiktok": str(
            Path(args.project_root)
            / "working_space"
            / "chanel_management"
            / "tiktok"
            / args.lesson_id
            / "caption.md"
        ),
        "facebook": str(
            Path(args.project_root)
            / "working_space"
            / "chanel_management"
            / "facebook"
            / args.lesson_id
            / "post.md"
        ),
    }
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    if not guest.is_file():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
