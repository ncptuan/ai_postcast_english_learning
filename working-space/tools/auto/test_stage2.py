"""python3 -m unittest test_stage2   (from this folder)"""

import json
import shutil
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

    def test_other_words_are_faults(self):
        self.assertEqual(self.faults(["three"], ["free"]), 1)
        self.assertEqual(self.faults(["one", "two", "three"], []), 3)
        self.assertEqual(self.faults([], ["um", "so", "you", "know"]), 4)
        self.assertTrue(stage2.misread({"missed": ["one", "two", "three"], "extra": [], "words": 20}, self.names))
        self.assertFalse(stage2.misread({"missed": ["one", "two"], "extra": [], "words": 20}, self.names))
        self.assertTrue(stage2.misread({"missed": ["one", "two"], "extra": [], "words": 4}, self.names))


class Get(unittest.TestCase):
    """get with a folder in place of the R2 bucket."""

    def setUp(self):
        self.top = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.top)
        self.ws, self.bucket = self.top / "ws", self.top / "bucket"
        tool = self.top / "r2.sh"
        tool.write_text(f'B="{self.bucket}"\ncase $1 in exists) [ -f "$B/$2" ];; get) cp "$B/$2" "$3";; pull) [ -d "$B/$2" ] && mkdir -p "$3" && cp -R "$B/$2/." "$3";; esac\n')
        for part in stage2.PARTS:
            for run in ("1", "2"):
                d = self.bucket / "A2-99" / run / part / "publish"
                d.mkdir(parents=True)
                (d / f"{part}.mp4").write_text(run)
                (d / "note.json").write_text("{}")
        for name, value in (("WS", self.ws), ("R2", tool)):
            p = mock.patch.object(stage2, name, value)
            p.start()
            self.addCleanup(p.stop)

    def get(self, force=False):
        with mock.patch("builtins.print"):
            return stage2.get(mock.Mock(id="A2-99", force=force))

    def test_nothing_before_a_run_is_good(self):
        with self.assertRaises(SystemExit):
            self.get()

    def test_brings_the_named_run_and_keeps_a_different_file(self):
        (self.bucket / "A2-99/latest.txt").write_text("1\n")
        self.assertEqual(self.get(), 0)
        got = sorted((self.ws / "publish").iterdir())
        self.assertEqual([f.name for f in got], sorted(f"{p}.mp4" for p in stage2.PARTS))
        self.assertEqual({f.read_text() for f in got}, {"1"})
        (self.bucket / "A2-99/latest.txt").write_text("2\n")
        with self.assertRaises(SystemExit):
            self.get()
        self.assertEqual({f.read_text() for f in got}, {"1"})
        self.get(force=True)
        self.assertEqual({f.read_text() for f in got}, {"2"})

    def test_a_missing_part_copies_nothing(self):
        (self.bucket / "A2-99/latest.txt").write_text("1\n")
        shutil.rmtree(self.bucket / "A2-99/1/lesson-short")
        with self.assertRaises(SystemExit):
            self.get()
        self.assertFalse(self.ws.exists())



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
        good = "early 0  max lag 0.20 s  words over 0.35 s late: []\nsubtitles over chalk: none\n"
        self.assertEqual(stage2.board_warnings(good), [])
        self.assertEqual(len(stage2.board_warnings('early 2  max lag 1 s  words over 0.35 s late: [[0.5,"x"]]\nsubtitles over chalk: ["a"]\n')), 3)

    def test_a_new_guest_gets_a_free_voice_once(self):
        ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, ws)
        shutil.copytree(stage2.WS / "tools/voice", ws / "tools/voice", ignore=lambda d, n: [x for x in n if not x.endswith(".json")])
        ep = ws / "episodes/scenario/A2-99"
        (ep / "script").mkdir(parents=True)
        (ep / "podcast").mkdir()
        (ep / "script/A2-99.txt").write_text("Narron: Hi.\nZoé: Hello.\n")
        (ep / "script/A2-99-lesson.txt").write_text("Narron: Hi.\n")
        (ep / "podcast/guest_into.md").write_text("| Mục | Giá trị |\n| --- | --- |\n| Tên | Zoé |\n| Giới tính | nữ |\n")
        before = json.loads((ws / stage2.VOICES).read_text())
        added = stage2.cast(ws, "A2-99")
        self.assertTrue(added["Zoé"].startswith("af_"))
        self.assertEqual(json.loads((ws / stage2.VOICES).read_text()), before | {"Zoé": {"kokoro": added["Zoé"]}})
        self.assertEqual(stage2.cast(ws, "A2-99"), {})

    def test_refused_commands_show_programs_only(self):
        d = [{"tool_name": "Bash", "tool_input": {"command": "cd /x && sed -n 1p SECRET=abc | awk '{print}'"}}, {"tool_name": "WebFetch", "tool_input": {"url": "https://x"}}]
        self.assertEqual(run_step.refused(d), ["Bash(cd sed awk)", "WebFetch"])


if __name__ == "__main__":
    unittest.main()
