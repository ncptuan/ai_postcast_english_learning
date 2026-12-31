import contextlib
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import checks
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


REAL = Path(__file__).resolve().parents[2]
CLEAN, DIRTY = ({"podcast": "pass", "lesson": "pass", "link": "pass", "changes": n} for n in (0, 2))


class LessonOnly(unittest.TestCase):
    """stage1 --only lesson on a small repository that holds the finished A2-03. No Claude; the checks are not run."""

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.ws = self.root / "working-space"
        plan = next(f for f in (REAL / "channel_planning/courses").glob("*/planning.md") if "| A2-03 |" in f.read_text(encoding="utf-8"))
        for src in [REAL / "channel_planning/auto-workflow.config.json", plan, *(REAL / "episodes/scenario/A2-03").rglob("*"), *(REAL / "publish/media/A2-03").rglob("*")]:
            if src.is_file() and src.suffix in (".md", ".txt", ".json", ".jpg") and "out" not in src.parts:
                to = self.ws / src.relative_to(REAL)
                to.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, to)
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "start")
        self.podcast = self.ws / "episodes/scenario/A2-03/script/A2-03.txt"
        self.lesson = self.ws / "episodes/scenario/A2-03/script/A2-03-lesson.txt"
        self.before, self.steps = self.podcast.read_text(encoding="utf-8"), []
        self.enterContext(mock.patch.object(checks, "estimate"))

    def git(self, *args):
        done = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def claude(self, root, step, ident, claude, transcript, review="", note="", only=""):
        self.assertEqual(only, "lesson")
        self.steps.append(step)
        for f in (self.podcast, self.lesson, self.ws / "tools/stray.txt"):
            f.parent.mkdir(exist_ok=True)
            with open(f, "a", encoding="utf-8") as out:
                out.write(f"Narron: {step}\n")
        if step in ("spec", "write"):
            with open(self.ws / "episodes/scenario/A2-03/spec.md", "a", encoding="utf-8") as out:
                out.write(f"{step}\n")
        return {"turns": 1, "secs": 1}

    def go(self, spec_ready=True, reports=(CLEAN,), redo=(), stop_after=""):
        said = list(reports)
        job = stage1.Stage1(self.root, {"id": "A2-03", "title": "x"}, self.claude, False, False, stop_after=stop_after, only="lesson", redo=redo)
        fake = {step: (lambda *_: said.pop(0)) if step in ("review", "final-check") else (lambda *_: {}) for step in checks.CHECKS}
        ready = mock.patch.object(checks, "spec_review", side_effect=None if spec_ready else checks.NotMet("no map"))
        with mock.patch.dict(checks.CHECKS, fake), ready, contextlib.redirect_stdout(io.StringIO()):
            job.open_branch()
            why = job.run()
            job.save("end")
        return job, why

    def test_the_podcast_is_put_back(self):
        job, why = self.go()
        self.assertEqual((why, self.steps), ("", ["write", "review", "visuals", "pack"]))
        self.assertEqual(self.git("branch", "--show-current"), "auto/A2-03-lesson")
        self.assertEqual(self.podcast.read_text(encoding="utf-8"), self.before)
        self.assertIn("Narron: pack", self.lesson.read_text(encoding="utf-8"))
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertNotIn("listen", job.body(""))
        self.assertIn("giữ nguyên", job.body(""))
        self.assertEqual(job.tag(""), "")
        self.assertEqual(json.loads(job.state_file.read_text(encoding="utf-8"))["only"], "lesson")

    def test_a_spec_without_a_map_comes_first(self):
        job, _ = self.go(spec_ready=False)
        self.assertEqual(self.steps, ["spec", "spec-review", "write", "review", "visuals", "pack"])
        now = stage1.pair_status.status(self.ws, "A2-03")
        self.assertEqual((now["podcast"]["write"]["state"], now["lesson"]["write"]["state"]), ("co", "co"))

    def test_a_bad_review_is_fixed_and_checked_again(self):
        job, _ = self.go(reports=(DIRTY, DIRTY, DIRTY))
        self.assertEqual(self.steps, ["write", "review", "review-fix", "final-check", "final-fix", "final-check", "visuals", "pack"])
        self.assertEqual(job.state["final"]["changes"], 2)

    def test_it_goes_on_where_it_stopped(self):
        _, why = self.go(stop_after="review")
        self.assertIn("review", why)
        self.git("checkout", "-q", "main")
        self.go()
        self.assertEqual(self.steps, ["write", "review", "visuals", "pack"])

    def test_a_merged_run_starts_from_nothing(self):
        self.go()
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-edit", "auto/A2-03-lesson")
        self.go()
        self.assertEqual(self.steps, ["write", "review", "visuals", "pack"] * 2)

    def test_the_owner_wants_another_word(self):
        self.go()
        self.git("checkout", "-q", "main")
        review = self.ws / "episodes/scenario/A2-03/owner-review.md"
        self.git("checkout", "-q", "auto/A2-03-lesson")
        review.write_text("## script\nChange line 3.\n", encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "owner")
        self.git("checkout", "-q", "main")
        self.steps.clear()
        self.go()
        self.assertEqual(self.steps, ["review-fix", "final-check", "visuals", "pack"])
        self.assertFalse(review.exists())

    def test_a_full_run_does_not_take_over_its_state(self):
        self.go()
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-edit", "auto/A2-03-lesson")
        full = stage1.Stage1(self.root, {"id": "A2-03", "title": "x"}, self.claude, False, False)
        self.assertRaises(SystemExit, full.open_branch)

    def origin(self) -> Path:
        there = Path(self.enterContext(tempfile.TemporaryDirectory())) / "origin.git"
        subprocess.run(["git", "init", "-q", "--bare", str(there)], check=True)
        self.git("remote", "add", "origin", str(there))
        return there

    def at_origin(self, there, path, branch="auto/A2-03-lesson"):
        done = subprocess.run(["git", "--git-dir", str(there), "show", f"{branch}:{path}"], capture_output=True, text=True)
        return done.stdout if done.returncode == 0 else None

    def rescue(self, runner_temp):
        env = {"RUNNER_TEMP": str(runner_temp), "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t"}
        with mock.patch.dict(os.environ, env), contextlib.redirect_stdout(io.StringIO()):
            return stage1.rescue(self.root, True)

    def test_a_broken_run_is_pushed(self):
        there, temp = self.origin(), Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.git("checkout", "-q", "-b", "auto/A2-03-script")
        ep = "working-space/episodes/scenario/A2-03"
        aside = temp / "narron-A2-03/aside/reviews"      # killed while the fresh listener could not see them
        aside.mkdir(parents=True)
        (aside / "old.md").write_text("earlier review")
        (self.root / ep / "reviews").mkdir(exist_ok=True)
        (self.root / ep / "reviews/half.md").write_text("half")
        self.lesson.write_text("half a lesson\n", encoding="utf-8")
        (self.root / ep / "spec.md").unlink()
        stray = self.ws / "stray.txt"
        stray.write_text("x")
        (self.root / ".git/index.lock").touch()
        self.assertEqual(self.rescue(temp), 0)
        at = lambda path: self.at_origin(there, path, "auto/A2-03-script")
        self.assertEqual(at(f"{ep}/script/A2-03-lesson.txt"), "half a lesson\n")
        self.assertEqual(at(f"{ep}/reviews/old.md"), "earlier review")
        self.assertIsNone(at(f"{ep}/reviews/half.md"))
        self.assertIsNotNone(at(f"{ep}/spec.md"))
        self.assertIsNone(at("working-space/stray.txt"))
        self.assertTrue(stray.exists())

    def test_a_broken_lesson_run_leaves_the_podcast(self):
        there, temp = self.origin(), Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.git("checkout", "-q", "-b", "auto/A2-03-lesson")
        self.lesson.write_text("half a lesson\n", encoding="utf-8")
        self.podcast.write_text("changed\n", encoding="utf-8")
        self.rescue(temp)
        ep = "working-space/episodes/scenario/A2-03/script"
        self.assertEqual(self.at_origin(there, f"{ep}/A2-03-lesson.txt"), "half a lesson\n")
        self.assertEqual(self.at_origin(there, f"{ep}/A2-03.txt"), self.before)

    def test_a_branch_that_moved_is_not_overwritten(self):
        there, temp = self.origin(), Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.git("checkout", "-q", "-b", "auto/A2-03-lesson")
        self.git("commit", "-q", "--allow-empty", "-m", "owner")
        self.git("push", "-q", "origin", "auto/A2-03-lesson")
        self.git("reset", "-q", "--hard", "HEAD~1")
        self.lesson.write_text("half\n", encoding="utf-8")
        with mock.patch.dict(os.environ, {"GITHUB_RUN_ID": "7", "GITHUB_ACTIONS": ""}):
            self.rescue(temp)
        path = "working-space/episodes/scenario/A2-03/script/A2-03-lesson.txt"
        self.assertEqual(self.at_origin(there, path, "auto/A2-03-lesson-partial-7"), "half\n")
        self.assertNotEqual(self.at_origin(there, path), "half\n")

    def test_nothing_to_rescue_on_main(self):
        there = self.origin()
        self.assertEqual(self.rescue(self.root / "temp"), 0)
        self.assertEqual(subprocess.run(["git", "--git-dir", str(there), "branch"], capture_output=True, text=True).stdout, "")

    def test_no_listener_step_and_no_missing_id(self):
        for args in (["--episode", "A2-03", "--only", "lesson", "--stop-after", "listen"], ["--only", "lesson"]):
            with mock.patch("sys.argv", ["stage1.py", "--no-remote", *args]):
                self.assertRaises(SystemExit, stage1.main)


class Pack(unittest.TestCase):
    def test_a_lesson_does_not_say_it_is_narron(self):
        """Another voice reads the lesson. The podcast may say it, and the label is not speech."""
        for line in ("Teacher: [warmly] Hi, I'm Narron. Today we start.", "Teacher: My name is Narron."):
            self.assertTrue(checks.NOT_NARRON.search(line))
        self.assertFalse(checks.NOT_NARRON.search("Teacher: [warmly] Hi. Today we start."))

    def test_the_sheet_has_the_title_of_the_new_script(self):
        want, got = checks.titles(REAL, "A2-03", "lesson")
        self.assertEqual(want, got)
        self.assertTrue(want.startswith("A2-03 | Lesson | "))
        self.assertEqual(*checks.titles(REAL, "A2-03", "podcast"))


if __name__ == "__main__":
    unittest.main()
