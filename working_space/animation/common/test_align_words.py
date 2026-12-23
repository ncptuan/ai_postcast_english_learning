"""Run: python3 animation/common/test_align_words.py (needs numpy)."""

import unittest

import numpy as np

import align_words


def word(t0, t1):
    return {"line": 1, "w": "x", "t0": t0, "t1": t1}


class SnapTest(unittest.TestCase):
    def test_finds_silence(self):
        tone = np.full(16000, 0.2, dtype=np.float32)
        audio = np.concatenate([tone, np.zeros(8000, dtype=np.float32), tone])
        self.assertEqual([(round(a, 2), round(b, 2)) for a, b in align_words.find_silences(audio)], [(1.0, 1.5)])

    def test_early_word_moves_to_the_voice(self):
        words = [word(0.5, 1.1), word(1.1, 2.0)]
        align_words.snap(words, [(1.0, 1.5)])
        self.assertEqual([(w["t0"], w["t1"]) for w in words], [(0.5, 1.0), (1.5, 2.0)])

    def test_late_word_moves_back(self):
        words = [word(0.5, 1.0), word(1.7, 2.0)]
        align_words.snap(words, [(1.0, 1.5)])
        self.assertEqual(words[1]["t0"], 1.5)

    def test_word_away_from_silence_stays(self):
        words = [word(0.0, 0.4), word(0.4, 0.7), word(1.5, 1.8), word(1.8, 2.2)]
        align_words.snap(words, [(0.7, 1.5)])
        self.assertEqual([w["t0"] for w in words], [0.0, 0.4, 1.5, 1.8])

    def test_short_last_word_is_not_a_start(self):
        words = [word(0.85, 1.05), word(1.05, 2.0)]
        align_words.snap(words, [(1.0, 1.5)])
        self.assertEqual([w["t0"] for w in words], [0.85, 1.5])

    def test_missed_words_skip_the_silence(self):
        words = [word(0.5, 1.0), word(None, None), word(None, None), word(1.9, 2.1)]
        silences = [(1.0, 1.5)]
        align_words.snap(words, silences)
        align_words.fill(words, silences)
        self.assertEqual([round(w["t0"], 2) for w in words], [0.5, 1.5, 1.7, 1.9])

    def test_missed_words_skip_a_silence_that_starts_a_little_later(self):
        words = [word(0.5, 0.76), word(None, None), word(1.8, 2.1)]
        align_words.fill(words, [(1.0, 1.4)])
        self.assertEqual((words[1]["t0"], words[1]["t1"]), (1.4, 1.8))

if __name__ == "__main__":
    unittest.main()
