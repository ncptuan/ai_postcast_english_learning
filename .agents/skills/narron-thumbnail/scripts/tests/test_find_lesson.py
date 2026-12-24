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
    plan = root / "working-space" / "channel_planning" / "courses" / course
    plan.mkdir(parents=True)
    (plan / "planning.md").write_text(f"| ID |\n| --- |\n| {lesson_id} |\n", encoding="utf-8")
    episode = root / "working-space" / "episodes" / "scenario" / lesson_id
    conv = episode / "podcast"
    conv.mkdir(parents=True)
    (episode / "spec.md").write_text("lesson", encoding="utf-8")
    (conv / "scenario.md").write_text("scenario", encoding="utf-8")
    (conv / "guest_into.md").write_text("guest", encoding="utf-8")


class FindLessonTest(unittest.TestCase):
    def test_one_lesson(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            plant(base, "english-learning-path-c2", "A1-01")
            result = run(base, "A1-01")
        self.assertEqual(result.returncode, 0, result.stderr)
        found = json.loads(result.stdout)
        self.assertEqual(found["course"], "beginning_to_c2")
        self.assertTrue(found["lesson"].endswith("episodes/scenario/A1-01/spec.md"))
        self.assertTrue(found["scenario"].endswith("A1-01/podcast/scenario.md"))
        self.assertTrue(found["guest"].endswith("A1-01/podcast/guest_into.md"))
        self.assertTrue(found["thumbnail"].endswith("media/A1-01/podcast/youtube/wide.jpg"))
        self.assertTrue(found["thumbnail_short"].endswith("media/A1-01/podcast/youtube/short.jpg"))
        self.assertTrue(found["upload"].endswith("media/A1-01/podcast/youtube/upload.md"))
        self.assertTrue(found["tiktok"].endswith("media/A1-01/podcast/tiktok/caption.md"))
        self.assertTrue(found["facebook"].endswith("media/A1-01/podcast/facebook/post.md"))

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
            plant(base, "english-learning-path-c2", "A1-01")
            guest = base / "working-space" / "episodes" / "scenario" / "A1-01" / "podcast" / "guest_into.md"
            guest.unlink()
            result = run(base, "A1-01")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIsNone(json.loads(result.stdout)["guest"])


if __name__ == "__main__":
    unittest.main()
