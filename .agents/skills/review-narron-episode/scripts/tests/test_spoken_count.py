#!/usr/bin/env python3
"""Tests for spoken_count.py. Run: python3 -m unittest scripts/tests/test_spoken_count.py"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "spoken_count.py"

SAMPLE = """Narron: [warmly] Welcome back.
Emilia: [tired] I'm tired. I'm happy too.
Narron: How are you?
"""


class SpokenCountTest(unittest.TestCase):
    def test_strips_names_and_tags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            episode = Path(tmp) / "A1-01.txt"
            episode.write_text(SAMPLE, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(episode)],
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["spoken_words"], 10)
        self.assertEqual(payload["minutes_at_160"], 0.1)

    def test_missing_file(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "no-such-episode.txt"],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("not a file", result.stderr)


if __name__ == "__main__":
    unittest.main()
