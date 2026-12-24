#!/usr/bin/env python3
"""Tests for check_cues.py. Run: python3 -m unittest skills/narron-video/scripts/tests/test_check_cues.py"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from check_cues import flags_for  # noqa: E402

CUES = Path("working-space/episodes/scenario/A1-01/video/A1-01/cues.json")
SCRIPT = SCRIPTS / "check_cues.py"


def cue(text, start, end, speaker="Narron"):
    return {"speaker": speaker, "text": text, "start": start, "end": end}


class CheckCuesTest(unittest.TestCase):
    def test_real_episode_passes(self):
        cues = json.loads(CUES.read_text())
        self.assertEqual(flags_for(cues), [])

    def test_collapsed_teaching_line_is_flagged(self):
        long = "Are you French? That one starts with are. Yes, I am. No, I'm not. We don't say yes."
        found = flags_for([
            cue("What's your name? Where are you from? Are you French? Are you from France?", 10, 15),
            cue(long, 20.0, 21.2),
        ])
        self.assertEqual(found[0]["line"], 2)
        self.assertIn("too short for the words", found[0]["reasons"])

    def test_cli_on_real_file(self):
        run = subprocess.run([sys.executable, str(SCRIPT), str(CUES)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0)
        self.assertTrue(json.loads(run.stdout)["ok"])

    def test_missing_file(self):
        run = subprocess.run([sys.executable, str(SCRIPT), "/tmp/does-not-exist-cues.json"], capture_output=True, text=True)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(json.loads(run.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
