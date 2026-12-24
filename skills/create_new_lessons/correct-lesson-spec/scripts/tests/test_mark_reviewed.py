#!/usr/bin/env python3
"""Tests for mark_reviewed.py. Run: python3 -m unittest scripts/tests/test_mark_reviewed.py"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "mark_reviewed.py"

PLAN = """# Planning

| ID | Tập | Đã tạo research chưa | Chi tiết |
| --- | --- | --- | --- |
| A1-01 | Gặp một người | Rồi | [A1-01](../lesson_plan/beginning_to_c2/A1-01.md) |
| A1-02 | Một ngày của tôi | Chưa | |

### Tập bậc A2

| ID | Tập | Đã tạo research chưa |
| --- | --- | --- |
| A2-01 | Sắp xếp ngày mai | Chưa |
"""


def write_spec(root: Path, lesson_id: str, heading: str) -> Path:
    spec_dir = root / "working-space" / "episodes" / "scenario" / lesson_id
    spec_dir.mkdir(parents=True)
    spec = spec_dir / "spec.md"
    spec.write_text(f"# {heading}\n\nNội dung.\n", encoding="utf-8")
    plan = root / "working-space" / "channel_planning" / "courses" / "sample-course"
    plan.mkdir(parents=True)
    (plan / "planning.md").write_text(PLAN, encoding="utf-8")
    return spec


def run(root: Path, spec: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--spec", str(spec), "--project-root", str(root), *extra],
        text=True,
        capture_output=True,
        check=False,
    )


class MarkReviewedTests(unittest.TestCase):
    def test_marks_only_the_named_row(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "A1-01", "A1-01 — Nội dung học thuật")
            result = run(root, spec)
            self.assertEqual(result.returncode, 0, result.stdout)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["id"], "A1-01")
            self.assertEqual(payload["previous"], "Rồi")
            text = (root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            self.assertIn("| A1-01 | Gặp một người | Reviewed | [A1-01](../lesson_plan/beginning_to_c2/A1-01.md) |", text)
            self.assertIn("| A1-02 | Một ngày của tôi | Chưa |", text)
            self.assertIn("| A2-01 | Sắp xếp ngày mai | Chưa |", text)

    def test_heading_mismatch_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "A1-01", "A1-02 — Nội dung học thuật")
            before = (root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            result = run(root, spec)
            self.assertEqual(result.returncode, 1)
            after = (root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            self.assertEqual(before, after)

    def test_duplicate_id_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "A1-01", "A1-01 — Nội dung học thuật")
            plan = root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md"
            plan.write_text(PLAN + "| A1-01 | Bản trùng | Chưa |\n", encoding="utf-8")
            before = plan.read_text(encoding="utf-8")
            result = run(root, spec)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(plan.read_text(encoding="utf-8"), before)

    def test_marks_ns_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "NS-01", "NS-01 — Đoạn nghe theo được")
            plan = root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md"
            plan.write_text(
                """# Planning

| ID | Tập | Đã tạo research chưa | Chi tiết |
| --- | --- | --- | --- |
| NS-01 | Đoạn nghe theo được | Rồi | [NS-01](../lesson_plan/english-listening-speaking-practice/NS-01.md) |
| NS-02 | Nhại cùng lúc | Chưa | |
""",
                encoding="utf-8",
            )
            result = run(root, spec)
            self.assertEqual(result.returncode, 0, result.stdout)
            text = plan.read_text(encoding="utf-8")
            self.assertIn(
                "| NS-01 | Đoạn nghe theo được | Reviewed | [NS-01](../lesson_plan/english-listening-speaking-practice/NS-01.md) |",
                text,
            )
            self.assertIn("| NS-02 | Nhại cùng lúc | Chưa |", text)

    def test_unknown_id_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "C2-08", "C2-08 — Nội dung học thuật")
            before = (root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8")
            result = run(root, spec)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(
                (root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md").read_text(encoding="utf-8"),
                before,
            )

    def test_same_id_in_two_courses_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = write_spec(root, "A1-01", "A1-01 — Nội dung học thuật")
            other = root / "working-space" / "channel_planning" / "courses" / "other-course"
            other.mkdir(parents=True)
            plan = root / "working-space" / "channel_planning" / "courses" / "sample-course" / "planning.md"
            other_plan = other / "planning.md"
            other_plan.write_text(plan.read_text(encoding="utf-8"), encoding="utf-8")
            before = plan.read_text(encoding="utf-8")
            result = run(root, spec)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertEqual(plan.read_text(encoding="utf-8"), before)
            self.assertEqual(other_plan.read_text(encoding="utf-8"), before)


if __name__ == "__main__":
    unittest.main()
