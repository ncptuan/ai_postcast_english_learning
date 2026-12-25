import json
import unittest
from pathlib import Path

from local_engine import LocalBackend, pieces

HERE = Path(__file__).resolve().parent


class LocalEngineTest(unittest.TestCase):
    def test_pieces_keep_every_word(self):
        text = 'One two. "Three four?" Five! ' + "word " * 80 + "end"
        got = pieces(text, 60)
        self.assertEqual(" ".join(got).split(), text.split())
        self.assertGreater(len(got), 1)

    def test_short_text_is_one_piece(self):
        self.assertEqual(pieces("Hi. You are here. Good."), ["Hi. You are here. Good."])

    def test_every_speaker_has_a_local_voice(self):
        voices = json.loads((HERE / "voicebox_voices.json").read_text())
        for name, spec in voices.items():
            LocalBackend().resolve(name, spec)

    def test_unknown_profile_stops(self):
        with self.assertRaises(SystemExit):
            LocalBackend().resolve("X", {"profile": "X", "engine": "chatterbox_turbo"})


if __name__ == "__main__":
    unittest.main()
