#!/usr/bin/env python3
"""Tests for resolve_review.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "resolve_review.py"
REAL_REVIEW = (
    Path(__file__).resolve().parents[5]
    / "working_space"
    / "evaluations"
    / "A1-07"
    / "self-review.md"
)


def run(review: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(review)],
        capture_output=True,
        text=True,
        check=False,
    )


def plant(root: Path, episode_id: str, review_parent: Path) -> Path:
    episode = root / "working_space" / "dialogue" / "episodes"
    episode.mkdir(parents=True)
    (episode / f"{episode_id}.txt").write_text("Narron: [warmly] Hi.\n", encoding="utf-8")
    conv = (
        root
        / "working_space"
        / "lesson_plan"
        / "beginning_to_c2"
        / "conversations"
        / episode_id
    )
    conv.mkdir(parents=True)
    (conv / "scenario.md").write_text("scenario", encoding="utf-8")
    (conv / "guest_into.md").write_text("guest", encoding="utf-8")
    review_parent.mkdir(parents=True, exist_ok=True)
    review = review_parent / "self-review.md"
    review.write_text("notes", encoding="utf-8")
    return review


class ResolveReviewTest(unittest.TestCase):
    def test_id_folder_directly_under_evaluations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            review = plant(root, "A1-07", root / "working_space" / "evaluations" / "A1-07")
            result = run(review)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["id"], "A1-07")
            self.assertTrue(payload["episode"].endswith("A1-07.txt"))
            self.assertTrue(payload["scenario"].endswith("scenario.md"))
            self.assertEqual(payload["missing"], [])

    def test_id_folder_under_self_review(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            review = plant(
                root,
                "NS-03",
                root / "working_space" / "evaluations" / "self-review" / "NS-03",
            )
            numbered = review.parent / "self-review-2.md"
            numbered.write_text("later notes", encoding="utf-8")
            result = run(numbered)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["id"], "NS-03")
            self.assertTrue(payload["episode"].endswith("NS-03.txt"))

    def test_folder_name_is_not_an_episode_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "working_space" / "dialogue" / "episodes").mkdir(parents=True)
            folder = root / "working_space" / "evaluations" / "notes"
            folder.mkdir(parents=True)
            review = folder / "self-review.md"
            review.write_text("notes", encoding="utf-8")
            result = run(review)
            self.assertEqual(result.returncode, 1)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["error"], "folder name is not an episode id")

    def test_missing_episode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "working_space" / "dialogue" / "episodes").mkdir(parents=True)
            folder = root / "working_space" / "evaluations" / "A1-09"
            folder.mkdir(parents=True)
            review = folder / "self-review.md"
            review.write_text("notes", encoding="utf-8")
            result = run(review)
            self.assertEqual(result.returncode, 1)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["error"], "spoken episode not found")
            self.assertIn("episode", payload["missing"])

    def test_real_a1_07_review(self) -> None:
        if not REAL_REVIEW.is_file():
            self.skipTest("A1-07 self-review is not in this checkout")
        result = run(REAL_REVIEW)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["id"], "A1-07")
        self.assertTrue(Path(payload["episode"]).is_file())
        self.assertTrue(Path(payload["scenario"]).is_file())


if __name__ == "__main__":
    unittest.main()
