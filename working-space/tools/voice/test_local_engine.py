import unittest
from pathlib import Path

from local_engine import LocalBackend, pieces
from render_dialogue import side_of
from voicebox_engine import voices_of

HERE = Path(__file__).resolve().parent


class LocalEngineTest(unittest.TestCase):
    def test_pieces_keep_every_word(self):
        text = 'One two. "Three four?" Five! ' + "word " * 80 + "end"
        got = pieces(text, 60)
        self.assertEqual(" ".join(got).split(), text.split())
        self.assertGreater(len(got), 1)

    def test_short_text_is_one_piece(self):
        self.assertEqual(pieces("Hi. You are here. Good."), ["Hi. You are here. Good."])

    def test_a_drill_is_read_one_by_one(self):
        """In one breath the voice said "we work" and "we are" twice (A1-02 and A1-03, 2026-12-27)."""
        self.assertEqual(pieces("With I, you, we, and they, the verb does not change. I work. You work. We work. They work."),
                         ["With I, you, we, and they, the verb does not change.", "I work.", "You work.", "We work.", "They work."])
        self.assertEqual(pieces("We make it short. I am, I'm. You are, you're. We are, we're.")[-3:], ["I am, I'm.", "You are, you're.", "We are, we're."])
        self.assertEqual(pieces("We go to the beach on Sundays. They live near here."), ["We go to the beach on Sundays. They live near here."])
        self.assertEqual(pieces("Listen to it. Play it. Works.")[-1], "Play it. Works.")   # never one word alone

    def test_only_a_drill_gets_a_new_name(self):
        engine = LocalBackend()
        self.assertEqual(engine.reading("chatterbox_turbo", "We go to the beach on Sundays. They live near here."), "")
        self.assertNotEqual(engine.reading("chatterbox_turbo", "I work. You work."), "")
        self.assertEqual(engine.reading("kokoro", "I work. You work."), "")

    def test_every_speaker_has_a_local_voice(self):
        for side in ("podcast", "lesson"):
            for name, spec in voices_of(HERE, side).items():
                LocalBackend().resolve(name, spec)

    def test_only_the_podcast_has_narrons_own_voice(self):
        podcast, lesson = voices_of(HERE, "podcast"), voices_of(HERE, "lesson")
        self.assertEqual(podcast["Narron"]["profile"], "Narron")
        self.assertEqual(list(lesson), ["Teacher"])
        self.assertIn("kokoro", lesson["Teacher"])
        self.assertNotIn("Teacher", podcast)
        self.assertEqual([side_of(Path(f"{n}.txt")) for n in ("A1-05", "A1-05-lesson", "episode.example")], ["podcast", "lesson", "podcast"])

    def test_unknown_profile_stops(self):
        with self.assertRaises(SystemExit):
            LocalBackend().resolve("X", {"profile": "X", "engine": "chatterbox_turbo"})


if __name__ == "__main__":
    unittest.main()
