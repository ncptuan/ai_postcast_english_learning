"""python3 -m unittest test_stage2   (from this folder)"""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import stage2
import run_step

L = [{"speaker": "Narron", "text": "Hi, I'm Narron. I see Andrés at Lucía's school."}, {"speaker": "Andrés", "text": "Yes. We have ten songs."}]


class Listen(unittest.TestCase):
    names = stage2.names_in(L)

    def faults(self, missed, extra, words=20):
        return stage2.faults({"missed": missed, "extra": extra, "words": words}, self.names)

    def test_names_come_from_inside_sentences(self):
        self.assertTrue({"narron", "andres", "lucia"} <= self.names)
        self.assertNotIn("we", self.names)
        self.assertNotIn("yes", self.names)
        self.assertFalse({"i", "a"} & self.names)

    def test_joined_words_and_names_are_not_faults(self):
        self.assertEqual(self.faults(["i", "am"], ["im"]), 0)
        self.assertEqual(self.faults(["more", "on"], ["moron"]), 0)
        self.assertEqual(self.faults(["narron"], ["a", "run"]), 0)

    def test_numbers_in_digits_are_not_faults(self):
        self.assertEqual(self.faults(["forty", "three", "sixteen"], ["43", "16"]), 0)
        self.assertEqual(self.faults(["sixty", "eight"], ["68"]), 0)
        self.assertEqual(self.faults(["sixteen"], ["60"]), 1)

    def test_other_words_are_faults(self):
        self.assertEqual(self.faults(["three"], ["free"]), 1)
        self.assertEqual(self.faults(["one", "two", "three"], []), 3)
        self.assertEqual(self.faults([], ["um", "so", "you", "know"]), 4)
        self.assertTrue(stage2.misread({"missed": ["one", "two", "three"], "extra": [], "words": 20}, self.names))
        self.assertFalse(stage2.misread({"missed": ["one", "two"], "extra": [], "words": 20}, self.names))
        self.assertTrue(stage2.misread({"missed": ["one", "two"], "extra": [], "words": 4}, self.names))

    def test_a_phrase_said_twice_is_always_read_again(self):
        found = {"missed": [], "extra": ["work", "we"], "words": 18}
        self.assertFalse(stage2.misread(found, self.names))
        self.assertTrue(stage2.misread(found | {"twice": ["we work"]}, self.names))


class Get(unittest.TestCase):
    """get with a folder in place of the R2 bucket."""

    def setUp(self):
        self.top = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.top)
        self.ws, self.bucket = self.top / "ws", self.top / "bucket"
        (self.bucket / "A2-99").mkdir(parents=True)
        tool = self.top / "r2.sh"
        tool.write_text(f'B="{self.bucket}"\ncase $1 in exists) [ -f "$B/$2" ];; get) cp "$B/$2" "$3";; esac\n')
        for name, value in (("WS", self.ws), ("R2", tool)):
            p = mock.patch.object(stage2, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.files = [stage2.P.video_file(self.ws, "A2-99", s, f) for s in stage2.SIDES for f in stage2.P.FORMS]
        self.fill("1")

    def fill(self, text):
        for f in self.files:
            (self.bucket / "A2-99" / f.name).write_text(text)

    def get(self, *ids, force=False):
        with mock.patch("builtins.print"):
            return stage2.get(mock.Mock(id=list(ids) or ["A2-99"], force=force))

    def test_brings_four_videos_and_keeps_a_different_file(self):
        self.assertEqual(len({f.name for f in self.files}), 4)
        self.assertEqual(self.get(), 0)
        self.assertEqual([f.read_text() for f in self.files], ["1"] * 4)
        self.fill("2")
        with self.assertRaises(SystemExit):
            self.get()
        self.assertEqual([f.read_text() for f in self.files], ["1"] * 4)
        self.get(force=True)
        self.assertEqual([f.read_text() for f in self.files], ["2"] * 4)

    def test_a_missing_video_copies_nothing(self):
        (self.bucket / "A2-99" / self.files[3].name).unlink()
        with self.assertRaises(SystemExit):
            self.get()
        self.assertFalse(self.ws.exists())

    def test_an_id_that_only_has_a_lesson(self):
        for f in self.files[:2]:
            (self.bucket / "A2-99" / f.name).unlink()
        (self.bucket / "A2-98").mkdir()
        for f in self.files[2:]:
            (self.bucket / "A2-98" / f.name.replace("A2-99", "A2-98")).write_text("8")
        self.assertEqual(self.get("A2-99", "A2-98"), 0)
        self.assertEqual([f.exists() for f in self.files], [False, False, True, True])
        self.assertEqual(stage2.P.video_file(self.ws, "A2-98", "lesson", "short").read_text(), "8")
        with self.assertRaises(SystemExit):
            self.get("A2-97")


class Rescue(unittest.TestCase):
    """A broken job stashes its files; the rescue job pushes them to a branch of their own."""

    def setUp(self):
        self.top = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.top)
        self.root, self.origin, self.out = self.top / "repo", self.top / "origin.git", self.top / "out"
        self.ws = self.root / "working-space"
        self.ep = self.ws / "episodes/scenario/A2-99"
        self.ep.mkdir(parents=True)
        (self.root / ".gitignore").write_text("*.mp3\n")
        (self.ep / "words.json").write_text("old")
        self.git("init", "-q", "--bare", str(self.origin), at=self.top)
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "start")
        self.git("remote", "add", "origin", str(self.origin))
        for name, value in (("ROOT", self.root), ("WS", self.ws), ("say", lambda *_: None)):
            p = mock.patch.object(stage2, name, value)
            p.start()
            self.addCleanup(p.stop)

    def git(self, *args, at=None):
        return subprocess.run(["git", *args], cwd=at or self.root, check=True, capture_output=True, text=True).stdout

    def pushed(self):
        return self.git("--git-dir", str(self.origin), "ls-tree", "-r", "--name-only", "auto/A2-99-lesson-video-partial").split()

    def test_stash_takes_new_and_changed_text_only(self):
        (self.ep / "words.json").write_text("new")
        (self.ep / "cues.json").write_text("new")
        (self.ep / "a.mp3").write_text("sound")
        (self.ep / "a.mp4").write_text("video")
        (self.ws / "stray.txt").write_text("x")
        with mock.patch.dict("os.environ", {"STAGE2_OUT": str(self.out)}):
            stage2.stash(mock.Mock(id="A2-99"))
        self.assertEqual(sorted(f.name for f in self.out.rglob("*") if f.is_file()), ["cues.json", "words.json"])

    def test_rescue_pushes_a_branch_of_its_own(self):
        (self.ep / "words.json").write_text("new")
        (self.ep / "a.mp4").write_text("video")
        stage2.rescue(mock.Mock(id="A2-99", side="lesson", no_remote=False))
        self.assertIn("working-space/episodes/scenario/A2-99/words.json", self.pushed())
        self.assertNotIn("working-space/episodes/scenario/A2-99/a.mp4", self.pushed())

    def test_nothing_made_pushes_nothing(self):
        stage2.rescue(mock.Mock(id="A2-99", side="both", no_remote=False))
        self.assertEqual(self.git("--git-dir", str(self.origin), "branch"), "")


class Choose(unittest.TestCase):
    def test_many_lessons_and_one_podcast(self):
        go, left = stage2.choose([("A1-02", "lesson"), ("A2-04", "both"), ("A2-05", "both"), ("A1-03", "lesson"), ("A1-04", "lesson")],
                                 lambda ident, side: "chưa viết" if ident == "A1-03" else "")
        self.assertEqual(go, [("A1-02", "lesson"), ("A2-04", "both"), ("A1-04", "lesson")])
        self.assertEqual([line[:5] for line in left], ["A2-05", "A1-03"])

    def test_ids_may_be_written_in_many_ways(self):
        seen = []
        with mock.patch.object(stage2, "choose", lambda wanted, refuse: (seen.extend(wanted), ([], []))[1]), mock.patch.object(stage2, "say"):
            stage2.prep(mock.Mock(episode=" A1-02, A1-03  A1-02;A1-04 ", side="lesson", redo=""))
            with self.assertRaises(SystemExit):
                stage2.prep(mock.Mock(episode="A1-02 A1-03", side="lesson", redo="14"))
        self.assertEqual(seen, [("A1-02", "lesson"), ("A1-03", "lesson"), ("A1-04", "lesson")])


class Sides(unittest.TestCase):
    """why_not on a copy of A2-03, the first ID that is complete."""

    def setUp(self):
        self.ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.ws)
        for part in ("episodes/scenario/A2-03", "publish/media/A2-03"):
            shutil.copytree(stage2.WS / part, self.ws / part, ignore=shutil.ignore_patterns("*.mp3", "*.mp4", "*.wav", "out", "*-parts"))
        shutil.copytree(stage2.WS / "channel_planning/courses", self.ws / "channel_planning/courses")
        self.ep = self.ws / "episodes/scenario/A2-03"
        self.stamps = self.ep / "stamps.json"
        kept = {k: v for k, v in json.loads(self.stamps.read_text()).items() if k.endswith(("write", "publish"))}
        self.stamps.write_text(json.dumps(kept))

    def stamp(self, side):
        made = json.loads(self.stamps.read_text())
        folder = stage2.P.video_dir(self.ws, "A2-03", side)
        file = folder / ("board.json" if side == "lesson" else "lesson.json")
        made[f"{side}.audio"] = {f"episodes/scenario/A2-03/audio/x-{side}.mp3": "not here"}
        made[f"{side}.video"] = {str(file.relative_to(self.ws)): stage2.pair_status.digest(file)}
        self.stamps.write_text(json.dumps(made))
        return file

    def why(self, *sides, again=False):
        return stage2.why_not(self.ws, "A2-03", sides or stage2.SIDES, again)

    def test_an_approved_side_does_not_stop_the_other(self):
        self.assertEqual(self.why(), "")
        board = self.stamp("lesson")
        self.assertIn("lesson đã có video được duyệt", self.why())
        self.assertIn("lesson đã có video được duyệt", self.why("lesson"))
        self.assertEqual((self.why("podcast"), self.why(again=True)), ("", ""))
        board.write_text(board.read_text() + "\n")          # the lesson was made again
        self.assertEqual(self.why("lesson"), "")

    def test_a_board_for_older_words_is_refused(self):
        board = stage2.P.video_dir(self.ws, "A2-03", "lesson") / "board.json"
        self.assertEqual(stage2.board_strays(self.ws, "A2-03"), [])
        board.write_text(board.read_text().replace('"2:keys"', '"2:bags"'))      # a word the script does not have
        self.assertEqual(set(stage2.board_strays(self.ws, "A2-03")), {"2:bags"})
        self.assertIn("lời cũ", self.why("lesson"))
        self.assertEqual(self.why("podcast"), "")

    def test_only_the_side_that_is_made_has_to_be_ready(self):
        (stage2.P.video_dir(self.ws, "A2-03", "podcast") / "lesson.json").unlink()
        self.assertIn("thiếu lesson.json", self.why())
        self.assertEqual(self.why("lesson"), "")


class Breathe(unittest.TestCase):
    def setUp(self):
        self.ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.ws)
        stage2.P.video_dir(self.ws, "A2-99", "lesson").mkdir(parents=True)
        self.length = 10.0

    def go(self, gaps, added=None):
        def record(ident, side, take, more):
            self.length += sum(more.values()) if added is None else added
        words = [{"line": 1, "w": "One.", "t0": 0, "t1": .5}, {"line": 2, "w": "Two.", "t0": 1, "t1": 1.5}, {"line": 3, "w": "Three.", "t0": 2, "t1": 2.5}]
        with mock.patch.multiple(stage2, WS=self.ws, record=record, seconds=lambda f: self.length, silence_needed=lambda i: gaps):
            return stage2.breathe("A2-99", words, 1)[0]

    def test_words_move_with_the_silence(self):
        self.assertEqual([(w["t0"], w["t1"]) for w in self.go({2: .5, 3: .25})], [(0, .5), (1.5, 2.0), (2.75, 3.25)])
        self.assertEqual(json.loads((stage2.P.video_dir(self.ws, "A2-99", "lesson") / "words.json").read_text())[2]["t0"], 2.75)

    def test_nothing_to_add_changes_nothing(self):
        self.assertEqual([w["t0"] for w in self.go({})], [0, 1, 2])
        self.assertEqual(self.length, 10)

    def test_a_recording_that_did_not_grow_as_asked_stops(self):
        with self.assertRaises(SystemExit):
            self.go({2: .5}, added=0)


class Takes(unittest.TestCase):
    """best_takes with a pretend voice and a pretend listener."""

    def setUp(self):
        self.ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.ws)
        ep = self.ws / "episodes/scenario/A2-99"
        (ep / "script").mkdir(parents=True)
        (ep / "script/A2-99.txt").write_text("Narron: one two three four.\nBruno: five six seven eight.\nNarron: nine ten.\n")
        (self.ws / "tools/voice").mkdir(parents=True)
        (self.ws / stage2.VOICES).write_text(json.dumps({"Narron": {"profile": "Narron"}, "Bruno": {"kokoro": "am_onyx"}}))
        self.folder = ep / "audio/A2-99-local-parts"
        self.recorded = []
        for name, value in (("WS", self.ws), ("record", self.record), ("listen", self.listen)):
            p = mock.patch.object(stage2, name, value)
            p.start()
            self.addCleanup(p.stop)

    def record(self, ident, side, take):
        self.folder.mkdir(parents=True, exist_ok=True)
        for n, who in ((1, "Narron"), (2, "Bruno"), (3, "Narron")):
            f = self.folder / f"{n:03d}_{who}_x.wav"
            if not f.exists():
                f.write_text(str(take))
                self.recorded.append((n, take))

    def listen(self, ident, side, tmp):
        heard = {}
        for f in self.folder.glob("*.wav"):
            n, wrong = int(f.name[:3]), self.wrong.get((int(f.name[:3]), f.read_text()), 0)
            if wrong:
                heard[n] = {"missed": ["w"] * wrong, "extra": [], "words": 4}
        return [], heard

    def go(self, take=1, redo=()):
        return stage2.best_takes("A2-99", "podcast", self.ws, take, list(redo))

    def test_only_the_wrong_line_is_read_again(self):
        self.wrong = {(1, "1"): 3}
        *_, heard, _, again = self.go()
        self.assertEqual((heard, again), ({}, [1]))
        self.assertEqual(self.recorded, [(1, 1), (2, 1), (3, 1), (1, 101)])

    def test_a_guest_is_reported_and_not_read_again(self):
        self.wrong = {(2, "1"): 4}
        *_, heard, _, again = self.go()
        self.assertEqual((list(heard), again), ([2], []))

    def test_a_lesson_is_not_read_again(self):
        """Its voice is a Kokoro voice too, whatever the podcast's Narron is."""
        ep = self.ws / "episodes/scenario/A2-99"
        (ep / "script/A2-99-lesson.txt").write_text("Teacher: one two three four.\nTeacher: five six.\nTeacher: nine ten.\n")
        (self.ws / "tools/voice/lesson_voices.json").write_text(json.dumps({"Teacher": {"kokoro": "af_heart"}}))
        self.wrong = {(1, "1"): 4}
        *_, heard, _, again = stage2.best_takes("A2-99", "lesson", self.ws, 1, [])
        self.assertEqual((list(heard), again), ([1], []))

    def test_the_best_reading_is_kept(self):
        self.wrong = {(1, "1"): 3, (1, "101"): 4, (1, "102"): 4}
        self.go()
        self.assertEqual((self.folder / "001_Narron_x.wav").read_text(), "1")
        self.wrong = {(1, "5"): 4, (1, "501"): 3, (1, "502"): 4}
        self.go(5, [1])
        self.assertEqual((self.folder / "001_Narron_x.wav").read_text(), "501")

    def test_redo_reads_only_the_named_line(self):
        self.wrong = {}
        self.go()
        self.recorded.clear()
        self.go(7, [3])
        self.assertEqual(self.recorded, [(3, 7)])
        with self.assertRaises(SystemExit):
            self.go(7, [9])


class Rest(unittest.TestCase):
    def test_flagged_subtitles_take_the_word_times(self):
        cues = [{"start": 0, "end": 5}, {"start": 4.9, "end": 5.0}, {"start": 9, "end": 10}]
        stage2.mend_cues(cues, [{"line": 2, "t0": 3.0, "t1": 3.4}, {"line": 2, "t0": 7, "t1": 9.5}], [2])
        self.assertEqual(cues, [{"start": 0, "end": 2.96}, {"start": 3.0, "end": 8.96}, {"start": 9, "end": 10}])

    def test_board_warnings(self):
        good = "early 0  max lag 0.20 s  words over 0.35 s late: []\nsubtitles over chalk: none\nchalk on chalk: none\n"
        self.assertEqual(stage2.board_warnings(good), [])
        self.assertEqual(len(stage2.board_warnings('early 2  max lag 1 s  words over 0.35 s late: [[0.5,"x"]]\nsubtitles over chalk: ["a"]\nchalk on chalk: [[3,"a","b"]]\n')), 4)
        self.assertEqual(stage2.board_warnings(good + "wiped too soon: none\n"), [])
        self.assertEqual(stage2.board_warnings(good + 'wiped too soon: [["7:Can","k6b",0.19],["9:And","one word",0.8]]\n'), ["viết xong bị lau quá nhanh: câu 7 «k6b» đứng 0.19 giây"])

    def test_the_pull_request_of_a_lesson_only(self):
        ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, ws)
        with mock.patch.object(stage2, "WS", ws), mock.patch.dict("os.environ", {"GITHUB_REPOSITORY": "a/b", "STAGE2_OUT": ""}):
            stage2.write_note("A2-99", "voice-lesson", {"listen": []})
            for form in stage2.P.FORMS:
                stage2.write_note("A2-99", f"video-lesson-{form}", {"seconds": 200, "mb": 30, "warnings": []})
            text, look = stage2.body("A2-99", "Tên", "auto/A2-99-lesson-video", ("lesson",))
        self.assertFalse(look)
        self.assertIn("Podcast giữ nguyên", text)
        self.assertNotIn("podcast-long", text)
        self.assertEqual(text.count("| 3:20 |"), 2)

    def test_a_new_guest_gets_a_free_voice_once(self):
        ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, ws)
        shutil.copytree(stage2.WS / "tools/voice", ws / "tools/voice", ignore=lambda d, n: [x for x in n if not x.endswith(".json")])
        ep = ws / "episodes/scenario/A2-99"
        (ep / "script").mkdir(parents=True)
        (ep / "podcast").mkdir()
        (ep / "script/A2-99.txt").write_text("Narron: Hi.\nZoé: Hello.\n")
        (ep / "script/A2-99-lesson.txt").write_text("Teacher: Hi.\n")
        (ep / "podcast/guest_into.md").write_text("| Mục | Giá trị |\n| --- | --- |\n| Tên | Zoé |\n| Giới tính | nữ |\n")
        before = json.loads((ws / stage2.VOICES).read_text())
        self.assertEqual(stage2.cast(ws, "A2-99", ("lesson",)), {})   # Teacher is not a guest
        added = stage2.cast(ws, "A2-99")
        self.assertTrue(added["Zoé"].startswith("af_"))
        self.assertEqual(json.loads((ws / stage2.VOICES).read_text()), before | {"Zoé": {"kokoro": added["Zoé"]}})
        self.assertEqual(stage2.cast(ws, "A2-99"), {})

    def test_refused_commands_show_programs_only(self):
        d = [{"tool_name": "Bash", "tool_input": {"command": "cd /x && sed -n 1p SECRET=abc | awk '{print}'"}}, {"tool_name": "WebFetch", "tool_input": {"url": "https://x"}}]
        self.assertEqual(run_step.refused(d), ["Bash(cd sed awk)", "WebFetch"])


if __name__ == "__main__":
    unittest.main()
