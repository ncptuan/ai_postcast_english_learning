import unittest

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


if __name__ == "__main__":
    unittest.main()
