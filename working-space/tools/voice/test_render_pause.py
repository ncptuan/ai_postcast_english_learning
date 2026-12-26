import tempfile
import unittest
from pathlib import Path
from unittest import mock

import voicebox_engine
from render_dialogue import parse_script, split_at_pauses

VOICES = {"Narron": "x"}


class PauseTest(unittest.TestCase):
    def test_pause_splits_turns(self):
        turns = parse_script("Narron: One.\n[pause 3]\nNarron: Two.\n", VOICES)
        self.assertEqual(turns, [("Narron", "One."), (None, "3"), ("Narron", "Two.")])
        self.assertEqual(split_at_pauses(turns), [([("Narron", "One.")], 3.0), ([("Narron", "Two.")], 0.0)])

    def test_two_pauses_add_up(self):
        turns = parse_script("Narron: One.\n[pause 3]\n[pause 1.5]\n", VOICES)
        self.assertEqual(split_at_pauses(turns), [([("Narron", "One.")], 4.5)])

    def test_no_pause_is_one_segment(self):
        turns = parse_script("Narron: [clear] One.\nand more\n", VOICES)
        self.assertEqual(turns, [("Narron", "[clear] One. and more")])
        self.assertEqual(split_at_pauses(turns), [(turns, 0.0)])

    def test_pause_first_is_an_error(self):
        with self.assertRaises(SystemExit):
            parse_script("[pause 3]\nNarron: One.\n", VOICES)


class PartsTest(unittest.TestCase):
    def test_a_rewritten_line_leaves_no_old_reading(self):
        backend = mock.Mock(parts_suffix="local-parts")
        backend.resolve.return_value = ("me", "chatterbox")
        backend.generate.side_effect = lambda profile, engine, text, part: part.write_bytes(text.encode())
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(voicebox_engine, "stitch"), mock.patch.object(voicebox_engine.shutil, "which", return_value="ffmpeg"):
            out = Path(tmp) / "A2-99.mp3"
            texts = lambda: sorted(p.read_text() for p in Path(tmp).glob("A2-99-local-parts/*.wav"))
            for words, made in ((["One.", "Two."], 2), (["One.", "Three."], 3)):
                voicebox_engine.render([("Narron", w) for w in words], {"Narron": {}}, out, 1.0, backend)
                self.assertEqual((texts(), backend.generate.call_count), (sorted(words), made))

    def test_more_silence_goes_before_the_named_line(self):
        backend = mock.Mock(parts_suffix="local-parts")
        backend.resolve.return_value = ("me", "chatterbox")
        backend.generate.side_effect = lambda profile, engine, text, part: part.write_bytes(b"x")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(voicebox_engine, "stitch") as stitch, mock.patch.object(voicebox_engine.shutil, "which", return_value="ffmpeg"):
            turns = [("Narron", "One."), (None, "3"), ("Narron", "Two."), ("Narron", "Three.")]
            voicebox_engine.render(turns, {"Narron": {}}, Path(tmp) / "x.mp3", 1.0, backend, {2: .5, 3: .25})
            short = voicebox_engine.PAUSE_SECONDS
            self.assertEqual([pause for *_, pause in stitch.call_args[0][0]], [3.5, short + .25, short])
            for line in (1, 4):       # nothing stands before line 1, and there is no line 4
                with self.assertRaises(SystemExit):
                    voicebox_engine.render(turns, {"Narron": {}}, Path(tmp) / "x.mp3", 1.0, backend, {line: 1})


if __name__ == "__main__":
    unittest.main()
