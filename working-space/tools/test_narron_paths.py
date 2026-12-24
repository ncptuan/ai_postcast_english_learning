import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import narron_paths as P  # noqa: E402


class NarronPathsTest(unittest.TestCase):
    def test_episode_of(self):
        self.assertEqual(P.episode_of("A1-05"), ("A1-05", "podcast"))
        self.assertEqual(P.episode_of("NS-01-lesson"), ("NS-01", "lesson"))
        self.assertIsNone(P.episode_of("episode.example"))

    def test_javascript_twin_agrees(self):
        code = (
            f"import * as p from {json.dumps((HERE / 'narron_paths.mjs').as_uri())};"
            "const out = ['A1-05', 'A1-05-lesson'].map(s => { const {ident, side} = p.episodeOf(s);"
            "return [p.audioFile(ident, side), p.videoDir(ident, side), p.videoFile(ident, side, 'long'), p.videoFile(ident, side, 'short')]; });"
            "console.log(JSON.stringify(out));"
        )
        got = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", code], text=True))
        ws = P.WORKSPACE
        want = [[str(P.audio(ws, "A1-05", s)), str(P.video_dir(ws, "A1-05", s)),
                 *(str(P.video_file(ws, "A1-05", s, form)) for form in P.FORMS)] for s in ("podcast", "lesson")]
        self.assertEqual(got, want)


if __name__ == "__main__":
    unittest.main()
