import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gate
import run_step
import select_episode
import stage1

TABLE = """| ID | Tập | Trục | Đã tạo research chưa | Chi tiết |
| --- | --- | --- | --- | --- |
| A2-01 | Một | x | Reviewed | |
| A2-02 | Hai | x | Rồi | |
| A2-03 | Ba | x | Chưa | |

| ID | Tập | Đã tạo research chưa |
| --- | --- | --- |
| B1-01 | Bốn | Chưa |
"""


class Select(unittest.TestCase):
    def setUp(self):
        self.ws = Path(self.enterContext(tempfile.TemporaryDirectory()))
        (self.ws / "channel_planning/courses/c").mkdir(parents=True)
        self.plan = self.ws / "channel_planning/courses/c/planning.md"
        self.plan.write_text(TABLE, encoding="utf-8")
        (self.ws / "channel_planning/auto-workflow.config.json").write_text(json.dumps({"queue": [{"course": "c", "ids": "A2-"}]}))

    def test_first_waiting_row(self):
        self.assertEqual(select_episode.select(self.ws)["id"], "A2-03")

    def test_queue_ends_at_its_level(self):
        self.plan.write_text(TABLE.replace("| Ba | x | Chưa |", "| Ba | x | Reviewed |"), encoding="utf-8")
        with self.assertRaises(select_episode.NothingToDo):
            select_episode.select(self.ws)

    def test_named_row_outside_the_queue(self):
        self.assertEqual(select_episode.select(self.ws, "B1-01")["title"], "Bốn")

    def test_bad_names(self):
        for bad in ("A2-99", "../x", "A2-03; rm"):
            with self.assertRaises(SystemExit):
                select_episode.select(self.ws, bad)


class Gate(unittest.TestCase):
    def test_table(self):
        for (gay, cung), want in {(0, 0): 8, (0, 3): 8, (0, 4): 7.5, (0, 9): 7, (1, 0): 6.5, (2, 0): 6, (5, 0): 5}.items():
            self.assertEqual(gate.score(gay, cung), want)

    def test_marker_must_be_there_once(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "review.md"
            line = "<!-- narron-gate: gay=0 cung=3 -->\n"
            for text, ok in ((line, True), ("no", False), (line * 2, False)):
                f.write_text(text)
                if ok:
                    self.assertEqual(gate.faults(f)["score"], 8)
                else:
                    self.assertRaises(ValueError, gate.faults, f)

    def test_newest_counts_in_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            for name in ("review.md", "review-v2.md", "review-v10.md", "review-notes.md"):
                (Path(d) / name).touch()
            self.assertEqual(gate.newest(Path(d)).name, "review-v10.md")


class Claude(unittest.TestCase):
    def test_keys_do_not_reach_claude(self):
        seen = {}

        def fake(cmd, env, **_):
            seen.update(env)
            return mock.Mock(stdout=json.dumps({"type": "result", "num_turns": 3}), stderr="", returncode=0)
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"GH_TOKEN": "a", "R2_SECRET_ACCESS_KEY": "b", "ELEVENLABS_API_KEY": "c", "CLAUDE_CODE_OAUTH_TOKEN": "d"}), \
                mock.patch.object(run_step.subprocess, "run", fake):
            run_step.run(Path(d), "write", "A2-03", {"model": "m", "effort": "medium"}, Path(d) / "t.jsonl")
        self.assertEqual({k for k in seen if "TOKEN" in k or "KEY" in k}, {"CLAUDE_CODE_OAUTH_TOKEN"})

    def test_web_only_for_the_spec(self):
        c = {"model": "m", "effort": "medium"}
        for step in run_step.STEPS:
            cmd = run_step.command(step, "x", c)
            allowed = cmd[cmd.index("--allowedTools"):cmd.index("--disallowedTools")]
            self.assertEqual("WebFetch" in allowed, step in ("spec", "spec-review"), step)

    def test_failures_are_told_apart(self):
        for text, kind in {"You've hit your limit: usage limit reached": "quota", "Invalid API key. Please run /login": "auth", "Overloaded": "transient", "boom": "other"}.items():
            with self.assertRaises(run_step.StepFailed) as got:
                run_step.outcome(json.dumps({"type": "result", "is_error": True, "result": text}), "", 1)
            self.assertEqual(got.exception.kind, kind)

    def test_silence_is_a_failure(self):
        self.assertRaises(run_step.StepFailed, run_step.outcome, "", "", 0)


class Owner(unittest.TestCase):
    def test_sections(self):
        self.assertEqual(stage1.sections("# x\n<!-- help -->\n## script\nChange line 3.\n## pack\n\n"), {"script": "Change line 3."})

    def test_nothing_is_missed(self):
        for text in ("## scritp\nx", "loose words\n## script\nx"):
            self.assertRaises(SystemExit, stage1.sections, text)


if __name__ == "__main__":
    unittest.main()
