#!/usr/bin/env python3
"""Tests for find_lesson.py."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "find_lesson.py"


def run(root: Path, lesson_id: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), lesson_id, "--project-root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def plant(root: Path, course: str, lesson_id: str) -> None:
    lesson = root / "working_space" / "lesson_plan" / course
    lesson.mkdir(parents=True, exist_ok=True)
    (lesson / f"{lesson_id}.md").write_text("lesson", encoding="utf-8")
    conv = lesson / "conversations" / lesson_id
    conv.mkdir(parents=True)
    (conv / "scenario.md").write_text("scenario", encoding="utf-8")
    (conv / "guest_into.md").write_text("guest", encoding="utf-8")


class FindLessonTest(unittest.TestCase):
    def test_one_lesson(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            plant(base, "beginning_to_c2", "A1-01")
            result = run(base, "A1-01")
        self.assertEqual(result.returncode, 0, result.stderr)
        found = json.loads(result.stdout)
        self.assertEqual(found["course"], "beginning_to_c2")
        self.assertTrue(found["lesson"].endswith("beginning_to_c2/A1-01.md"))
        self.assertTrue(found["scenario"].endswith("conversations/A1-01/scenario.md"))
        self.assertTrue(found["guest"].endswith("conversations/A1-01/guest_into.md"))
        self.assertTrue(found["thumbnail"].endswith("youtube/A1-01/wide.png"))
        self.assertTrue(found["thumbnail_short"].endswith("youtube/A1-01/short.png"))
        self.assertTrue(found["upload"].endswith("youtube/A1-01/upload.md"))
        self.assertTrue(found["tiktok"].endswith("tiktok/A1-01/caption.md"))
        self.assertTrue(found["facebook"].endswith("facebook/A1-01/post.md"))

    def test_missing_lesson(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            result = run(Path(tmp), "A1-99")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["found"], [])

    def test_missing_guest(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            plant(base, "beginning_to_c2", "A1-01")
            guest = (
                base
                / "working_space"
                / "lesson_plan"
                / "beginning_to_c2"
                / "conversations"
                / "A1-01"
                / "guest_into.md"
            )
            guest.unlink()
            result = run(base, "A1-01")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIsNone(json.loads(result.stdout)["guest"])

    def test_two_lessons(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            plant(base, "beginning_to_c2", "A1-01")
            plant(base, "other_course", "A1-01")
            result = run(base, "A1-01")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(len(json.loads(result.stdout)["found"]), 2)


if __name__ == "__main__":
    unittest.main()
