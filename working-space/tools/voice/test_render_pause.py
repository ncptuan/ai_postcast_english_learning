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


if __name__ == "__main__":
    unittest.main()
