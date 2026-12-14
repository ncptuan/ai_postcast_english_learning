#!/usr/bin/env python3
"""Tests for lesson_row.py. Run: python3 -m unittest scripts/tests/test_lesson_row.py"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "lesson_row.py"
PROJECT = Path(__file__).resolve().parents[4]

SAMPLE = """# Planning

| ID | Tập | Trục | Chất liệu trong cùng lần dừng | Chủ đề từ, mỗi tập 2–3 từ | Nghe hoặc viết trong chuyện | Đã tạo research chưa |
| --- | --- | --- | --- | --- | --- | --- |
| A2-01 | Sắp xếp ngày mai | Hiện tại tiếp diễn cho tương lai | | Đi lại và dịch vụ | Lịch | Chưa |
| A2-02 | Sẽ hay định | will và going to | | Đi lại và dịch vụ, lát khác | Thông báo ngắn | Chưa |
"""


def run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--project-root", str(root)],
        text=True,
        capture_output=True,
        check=False,
    )


def write_project(root: Path, planning: str, course: str = "sample-course") -> Path:
    plan = root / "working_space" / "courses" / course
    plan.mkdir(parents=True)
    (plan / "planning.md").write_text(planning, encoding="utf-8")
    return plan


class ShowTests(unittest.TestCase):
    def test_live_a1_row(self) -> None:
        result = run(PROJECT, "show", "A1-01")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["row"]["Trục"], "to be, câu hỏi và phủ định")
        self.assertEqual(payload["research"], "Reviewed")
        self.assertIn("A1-01.md", payload["detail"])
        self.assertTrue(payload["spec_exists"])
        ids = [item["id"] for item in payload["level_rows"]]
        self.assertIn("A1-02", ids)
        self.assertNotIn("A2-01", ids)

    def test_missing_id(self) -> None:
        result = run(PROJECT, "show", "A1-99")
        self.assertEqual(result.returncode, 1)
        self.assertFalse(json.loads(result.stdout)["ok"])

    def test_bad_id(self) -> None:
        result = run(PROJECT, "show", "lesson-1")
        self.assertEqual(result.returncode, 2)


class MarkTests(unittest.TestCase):
    def test_mark_adds_column_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_project(root, SAMPLE)
            spec_dir = root / "working_space" / "lesson_plan" / "sample-course"
            spec_dir.mkdir(parents=True)
            (spec_dir / "A2-01.md").write_text("# A2-01\n", encoding="utf-8")

            missing = run(root, "mark", "A2-02")
            self.assertEqual(missing.returncode, 1)

            dry = run(root, "mark", "A2-01", "--dry-run")
            self.assertEqual(dry.returncode, 0, dry.stderr)
            text = (root / "working_space" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            self.assertNotIn("Chi tiết", text)

            marked = run(root, "mark", "A2-01")
            self.assertEqual(marked.returncode, 0, marked.stderr)
            text = (root / "working_space" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            self.assertIn("| Chi tiết |", text)
            self.assertIn("[A2-01](../../lesson_plan/sample-course/A2-01.md)", text)
            a2_02 = next(line for line in text.splitlines() if line.startswith("| A2-02 |"))
            self.assertTrue(a2_02.rstrip().endswith("| Chưa |  |"))
            self.assertNotIn("[A2-02]", text)

            again = run(root, "mark", "A2-01")
            self.assertEqual(again.returncode, 0, again.stderr)
            again_text = (root / "working_space" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            self.assertEqual(text, again_text)
            payload = json.loads(again.stdout)
            self.assertFalse(payload["added_detail_column"])

    def test_same_id_in_two_courses_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = write_project(root, SAMPLE, "one-course")
            second = write_project(root, SAMPLE, "other-course")
            before = first.joinpath("planning.md").read_text(encoding="utf-8")
            result = run(root, "show", "A2-01")
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertFalse(json.loads(result.stdout)["ok"])
            self.assertEqual(first.joinpath("planning.md").read_text(encoding="utf-8"), before)
            self.assertEqual(second.joinpath("planning.md").read_text(encoding="utf-8"), before)

    def test_path_c2_keeps_its_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_project(root, SAMPLE, "english-learning-path-c2")
            spec_dir = root / "working_space" / "lesson_plan" / "beginning_to_c2"
            spec_dir.mkdir(parents=True)
            (spec_dir / "A2-01.md").write_text("# A2-01\n", encoding="utf-8")
            marked = run(root, "mark", "A2-01")
            self.assertEqual(marked.returncode, 0, marked.stderr)
            text = (root / "working_space" / "courses" / "english-learning-path-c2" / "planning.md").read_text(encoding="utf-8")
            self.assertIn("[A2-01](../../lesson_plan/beginning_to_c2/A2-01.md)", text)

    def test_listening_course_uses_its_own_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            planning = SAMPLE.replace("A2-01", "NS-01").replace("A2-02", "NS-02")
            write_project(root, planning, "english-listening-speaking-practice")
            spec_dir = root / "working_space" / "lesson_plan" / "english-listening-speaking-practice"
            spec_dir.mkdir(parents=True)
            (spec_dir / "NS-01.md").write_text("# NS-01\n", encoding="utf-8")
            shown = run(root, "show", "NS-01")
            self.assertEqual(shown.returncode, 0, shown.stderr)
            payload = json.loads(shown.stdout)
            self.assertTrue(payload["spec_path"].endswith("lesson_plan/english-listening-speaking-practice/NS-01.md"))
            self.assertNotIn("beginning_to_c2", payload["spec_path"])
            marked = run(root, "mark", "NS-01")
            self.assertEqual(marked.returncode, 0, marked.stderr)
            text = (root / "working_space" / "courses" / "english-listening-speaking-practice" / "planning.md").read_text(encoding="utf-8")
            self.assertIn("[NS-01](../../lesson_plan/english-listening-speaking-practice/NS-01.md)", text)


if __name__ == "__main__":
    unittest.main()
