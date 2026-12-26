"""python3 -m unittest working-space/tools/status/test_pair_status.py"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_status as ps  # noqa: E402

SHARED = "They live in Helsinki."
FILLER = " ".join(["word"] * 420)


class Tree(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.put("episodes/scenario/A1-05/spec.md", "spec")
        self.put("channel_planning/courses/c/planning.md", "| ID |\n| --- |\n| A1-05 |\n")

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, name, text="x"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def podcast(self, said=f'{SHARED} The hotel is in the left. I\'ll change it to "on the left".'):
        self.put("episodes/scenario/A1-05/podcast/scenario.md")
        self.put("episodes/scenario/A1-05/podcast/guest_into.md")
        self.put("episodes/scenario/A1-05/script/A1-05.txt", f"Linnea: [calm] {said}\n")

    def lesson(self, lines=(SHARED, "One.", "Two.", FILLER), pauses=3, table=None):
        text = "".join(f"Narron: [steady] {t}\n" + ("[pause 3]\n" if i < pauses else "") for i, t in enumerate(lines))
        self.put("episodes/scenario/A1-05/script/A1-05-lesson.txt", text)
        rows = "".join(f"| {i} | {t} | x |\n" for i, t in enumerate(table or lines, 1))
        self.put("episodes/scenario/A1-05/lesson.md", "| # | Lời | Bảng |\n| --- | --- | --- |\n" + rows)
        self.put("episodes/scenario/A1-05/pair.md",
                 f'## Câu chung\n\n1. {SHARED}\n\n## Việc giao nghe\n\n'
                 '**Đáp án, không đưa vào lesson:** `"The hotel is in the left."` Sửa: `I\'ll change it to "on the left"`.\n')

    def states(self, side):
        return {k: v["state"] for k, v in ps.status(self.root, "A1-05")[side].items()}

    def test_four_cases(self):
        for has_podcast, has_lesson in ((False, False), (True, False), (False, True), (True, True)):
            with self.subTest(podcast=has_podcast, lesson=has_lesson):
                self.tearDown()
                self.setUp()
                if has_podcast:
                    self.podcast()
                if has_lesson:
                    self.lesson()
                self.assertEqual(self.states("podcast")["write"], "co" if has_podcast else "chua")
                self.assertEqual(self.states("lesson")["write"], "co" if has_lesson else "chua")

    def test_half_done_names_the_missing_file(self):
        self.put("episodes/scenario/A1-05/podcast/scenario.md")
        info = ps.status(self.root, "A1-05")["podcast"]["write"]
        self.assertEqual(info["state"], "do")
        self.assertIn("episodes/scenario/A1-05/script/A1-05.txt", info["missing"])

    def test_video_needs_both_files(self):
        self.put("publish/media/A1-05/lesson/long/A1-05-lesson.mp4")
        self.assertEqual(self.states("lesson")["video"], "do")
        self.put("publish/media/A1-05/lesson/short/A1-05-lesson.vertical.mp4")
        self.assertEqual(self.states("lesson")["video"], "co")
        self.assertEqual(self.states("podcast")["video"], "chua")

    def test_thumbnail_may_be_jpg_on_both_sides(self):
        for name in ("A1-05", "A1-05-lesson"):
            side = "lesson" if name.endswith("-lesson") else "podcast"
            for file in ("long/wide.jpg", "short/short.jpg", "long/upload.md", "short/caption.md", "long/post.md"):
                self.put(f"publish/media/A1-05/{side}/{file}")
        self.assertEqual(self.states("lesson")["publish"], "co")
        self.assertEqual(self.states("podcast")["publish"], "co")

    def test_stale_only_after_recorded_input_changes(self):
        self.lesson()
        self.put("episodes/scenario/A1-05/audio/A1-05-lesson.mp3")
        self.put("episodes/scenario/A1-05/video/A1-05-lesson/words.json")
        self.put("episodes/scenario/A1-05/script/A1-05-lesson.txt", "Narron: [steady] changed\n")
        self.assertEqual(self.states("lesson")["audio"], "co")        # never recorded
        ps.record(self.root, "A1-05", "lesson", "audio")
        self.assertEqual(self.states("lesson")["audio"], "co")
        self.put("episodes/scenario/A1-05/script/A1-05-lesson.txt", "Narron: [steady] changed again\n")
        self.assertEqual(self.states("lesson")["audio"], "cu")

    def test_record_refuses_an_unfinished_stage(self):
        with self.assertRaises(ValueError):
            ps.record(self.root, "A1-05", "lesson", "audio")

    def test_link_passes(self):
        self.podcast()
        self.lesson()
        link = ps.status(self.root, "A1-05")["link"]
        self.assertEqual(link, {"state": "dat", "problems": []})

    def test_link_catches_lost_sentence_and_leaked_answer(self):
        self.podcast(said="Nothing here.")
        self.lesson(lines=("It is on the left.", "One.", "Two.", FILLER))
        problems = "\n".join(ps.status(self.root, "A1-05")["link"]["problems"])
        self.assertIn("câu chung không có trong podcast", problems)
        self.assertIn("câu chung không có trong lesson", problems)
        self.assertIn("câu đáp án không có trong podcast", problems)
        self.assertIn("lộ đáp án: on the left", problems)

    def test_lesson_script_rules(self):
        self.podcast()
        self.lesson(lines=(SHARED, "Too short."), pauses=1, table=(SHARED, "Another line."))
        problems = "\n".join(ps.status(self.root, "A1-05")["link"]["problems"])
        self.assertIn("khác nhau từ lượt 2", problems)
        self.assertIn("ngoài khoảng", problems)
        self.assertIn("[pause]", problems)

    def test_word_times_belong_to_the_lesson_audio_and_video(self):
        self.put("episodes/scenario/A1-05/audio/A1-05-lesson.mp3")
        self.assertEqual(self.states("lesson")["audio"], "do")
        for name in ("words.json", "board.json"):
            self.put("episodes/scenario/A1-05/video/A1-05-lesson/" + name)
        self.put("publish/media/A1-05/lesson/long/A1-05-lesson.mp4")
        self.put("publish/media/A1-05/lesson/short/A1-05-lesson.vertical.mp4")
        self.assertEqual(self.states("lesson")["audio"], "co")
        ps.record(self.root, "A1-05", "lesson", "video")
        self.put("episodes/scenario/A1-05/video/A1-05-lesson/words.json", "moved")
        self.assertEqual(self.states("lesson")["video"], "cu")

    def test_podcast_audio_needs_no_word_times(self):
        self.put("episodes/scenario/A1-05/audio/A1-05.mp3")
        self.assertEqual(self.states("podcast")["audio"], "co")

    def test_empty_file_is_missing(self):
        self.put("episodes/scenario/A1-05/audio/A1-05.mp3", "")
        self.assertEqual(self.states("podcast")["audio"], "chua")

    def test_answer_without_quotes_cannot_pass(self):
        self.podcast()
        self.lesson()
        self.put("episodes/scenario/A1-05/pair.md", f"## Câu chung\n\n1. {SHARED}\n\n**Đáp án:** `I'll change it to on the left`.\n")
        link = ps.status(self.root, "A1-05")["link"]
        self.assertEqual(link["state"], "loi")
        self.assertIn("chưa kiểm được", "\n".join(link["problems"]))

    def test_pauses_piled_at_the_end_do_not_count(self):
        self.podcast()
        self.lesson(pauses=0)
        path = self.root / "episodes/scenario/A1-05/script/A1-05-lesson.txt"
        path.write_text(path.read_text() + "[pause 3]\n" * 3)
        self.assertIn("lesson có 0 dòng [pause]", "\n".join(ps.status(self.root, "A1-05")["link"]["problems"]))

    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ps.main([*args, "--root", str(self.root)])
        return code, out.getvalue()

    def spec_with_map(self, *rows, theme=""):
        head = "# A1-05\n\n## Hai từ của tập\n\n| Từ | Loại |\n| --- | --- |\n" + "".join(f"| {w} | x |\n" for w in theme.split())
        body = "\n## Bản đồ bài giảng\n\n| Mã | Phần | Dạy gì | Phải nói | Podcast |\n| --- | --- | --- | --- | --- |\n"
        self.put("episodes/scenario/A1-05/spec.md", head + body + "".join(f"| {i} | {part} | x | {say} | {pod} |\n" for i, (part, say, pod) in enumerate(rows, 1)) + "\n## Nguồn\n\n| a | b | c | d | e |\n")

    FULL = [("dạng", "`She has fixed it`", "có"), ("cách tạo", "`go, went, gone`", ""), ("dùng khi", "`I've lost my keys`", ""), ("dấu hiệu", "`just` `already`", ""),
            ("không dùng khi", "`a long time ago`", ""), ("lỗi hay gặp", "không có: chưa thấy nguồn", "")]
    TAUGHT = (SHARED, "She has fixed it.", "Go, went, gone.", "I’ve lost my keys. Just, and already.", "Not with a long time ago.", " ".join(["word"] * 600))

    def problems(self):
        return "\n".join(ps.status(self.root, "A1-05")["link"]["problems"])

    def test_a_lesson_teaches_the_whole_map(self):
        self.podcast()
        self.spec_with_map(*self.FULL)
        self.lesson(lines=self.TAUGHT)
        self.assertEqual(self.problems(), "")
        self.lesson(lines=[t.replace("already", "yet") for t in self.TAUGHT])
        self.assertIn("chưa nói `already` (bản đồ, mục 4", self.problems())
        self.lesson(lines=(*self.TAUGHT[:-1], FILLER))
        self.assertIn("ngoài khoảng 550–950", self.problems())

    def test_a_lesson_is_not_only_about_the_podcast(self):
        self.podcast()
        self.spec_with_map(*self.FULL, theme="concert festival")
        self.lesson(lines=("A concert.", *self.TAUGHT))
        self.assertEqual(self.problems(), "")
        self.lesson(lines=("A concert.", "Two concerts.", "A festival.", *self.TAUGHT))
        self.assertIn("3/9 lượt của lesson dùng từ của podcast", self.problems())

    def test_half_of_the_questions_use_a_new_sentence(self):
        def asked(*answers):
            text = "Narron: [calm] She has visited us. I saw him yesterday.\n" + "".join(f"Narron: Number one. Blank?\n[pause 3]\nNarron: [happy] {a}\n" for a in answers)
            return ps.heard_answers(self.put("x.txt", text + "Narron: Bye.\n"))
        self.assertEqual(asked("Has. She has visited us.", "Saw. I saw him yesterday."), (2, [3, 5]))
        self.assertEqual(asked("Has. She has visited us.", "Yes. She has visited them."), (2, [3]))
        self.assertEqual(asked("Saw. She saw them.", "Saw. She saw them."), (2, [5]))      # the first question counts as said
        self.assertEqual(asked("Has. She has visited us. Use has with she."), (1, [3]))     # anywhere in the answer
        self.podcast()
        self.spec_with_map(*self.FULL)
        for last, problem in (("Not with a long time ago.", True), ("Not a long time ago.", False)):
            self.lesson(lines=(*self.TAUGHT, "One?", "She has fixed it.", "Two?", last, "Three?", "Go, went, sang.", "Bye."), pauses=0)
            txt = self.root / "episodes/scenario/A1-05/script/A1-05-lesson.txt"
            txt.write_text(txt.read_text().replace("?\n", "?\n[pause 3]\n"))
            self.assertEqual("2/3 câu hỏi có đáp án là câu bài đã nói rồi (lượt 8, 10)" in self.problems(), problem)

    def test_a_practice_lesson_says_what_to_do_tomorrow(self):
        self.put("episodes/scenario/NS-01/spec.md", "spec")
        text = "".join(f"Narron: {t}\n[pause 3]\n" for t in ("Copy this.", "Again.")) + f"Narron: {FILLER}\n"
        self.put("episodes/scenario/NS-01/script/NS-01-lesson.txt", text)
        self.put("episodes/scenario/NS-01/lesson.md", "".join(f"| {i} | {t} | x |\n" for i, t in enumerate(("Copy this.", "Again.", FILLER), 1)))
        self.assertIn("tomorrow", "".join(ps.check_lesson(self.root, "c", "NS-01")))
        for name in ("script/NS-01-lesson.txt", "lesson.md"):
            p = self.root / "episodes/scenario/NS-01" / name
            p.write_text(p.read_text().replace("Again.", "Again tomorrow."))
        self.assertEqual(ps.check_lesson(self.root, "c", "NS-01"), [])

    def test_the_map_answers_all_six_questions(self):
        self.assertEqual(self.run_main("map", "A1-05")[0], 1)          # no such section
        self.spec_with_map(*self.FULL)
        code, text = self.run_main("map", "A1-05")
        self.assertEqual((code, "đủ sáu phần, 6 mục" in text), (0, True))
        for rows, want in ((self.FULL[:3] + self.FULL[4:], "thiếu phần 'dấu hiệu'"), (self.FULL + [("mẹo", "`x`", "")], "phần 'mẹo'"),
                           (self.FULL + [("dạng", "have và has", "")], "cột 'Phải nói'"), ([(a, b, "") for a, b, _ in self.FULL], "cột 'Podcast'")):
            self.spec_with_map(*rows)
            code, text = self.run_main("map", "A1-05")
            self.assertEqual(code, 1)
            self.assertIn(want, text)

    def test_one_bad_id_does_not_hide_the_others(self):
        self.podcast()
        code, text = self.run_main("B9-99", "A1-05")
        self.assertEqual(code, 2)
        self.assertIn("lỗi: B9-99", text)
        self.assertIn("A1-05 (c)", text)
        code, text = self.run_main("B9-99", "A1-05", "--json")
        self.assertEqual(["error" in r for r in json.loads(text)], [True, False])

    def test_report_names_missing_youtube_links(self):
        self.put("publish/media/A1-05/podcast/long/link.md")
        self.assertIn("link YouTube podcast có · lesson chưa", self.run_main("A1-05")[1])

    def test_id_without_one_spec_is_an_error(self):
        with self.assertRaises(ValueError):
            ps.status(self.root, "B1-01")

    def actions(self, stage="write", **kw):
        return {side: v["action"] for side, v in ps.plan(self.root, "A1-05", stage, **kw)["sides"].items()}

    def test_plan_for_the_four_cases_and_the_existing_side_stays(self):
        for has_podcast, has_lesson in ((False, False), (True, False), (False, True), (True, True)):
            with self.subTest(podcast=has_podcast, lesson=has_lesson):
                self.tearDown()
                self.setUp()
                if has_podcast:
                    self.podcast()
                if has_lesson:
                    self.lesson()
                self.assertEqual(self.actions(), {"podcast": "skip" if has_podcast else "make",
                                                  "lesson": "skip" if has_lesson else "make"})
                before = ps.outputs(self.root, "A1-05")
                if not has_podcast:
                    self.podcast()
                if not has_lesson:
                    self.lesson()
                self.assertEqual(ps.changed_since(self.root, "A1-05", before), [])

    def test_plan_one_side_redo_finish_and_blocked(self):
        self.podcast()
        self.assertEqual(self.actions(only="lesson"), {"podcast": "off", "lesson": "make"})
        self.assertEqual(self.actions(redo=["podcast"])["podcast"], "redo")
        self.assertEqual(self.actions("video"), {"podcast": "blocked", "lesson": "blocked"})
        self.put("episodes/scenario/A1-05/lesson.md")
        self.assertEqual(self.actions()["lesson"], "finish")

    def test_verify_fails_when_an_existing_file_changes(self):
        self.podcast()
        saved = str(self.root / "before.json")
        self.assertEqual(self.run_main("snapshot", "A1-05", saved)[0], 0)
        self.lesson()
        self.assertEqual(self.run_main("verify", "A1-05", saved)[0], 0)
        self.put("episodes/scenario/A1-05/script/A1-05.txt", "Linnea: changed\n")
        code, text = self.run_main("verify", "A1-05", saved)
        self.assertEqual(code, 1)
        self.assertIn("episodes/scenario/A1-05/script/A1-05.txt", text)

    def recorded_lesson(self):
        self.lesson()
        self.put("episodes/scenario/A1-05/audio/A1-05-lesson.mp3")

    def test_plan_video_goes_on_when_only_the_word_times_are_missing(self):
        self.recorded_lesson()
        side = ps.plan(self.root, "A1-05", "video")["sides"]["lesson"]
        self.assertEqual(side["action"], "make")
        self.assertIn("words.json", side["text"])

    def test_plan_stops_on_a_stale_previous_stage(self):
        self.recorded_lesson()
        self.put("episodes/scenario/A1-05/video/A1-05-lesson/words.json")
        ps.record(self.root, "A1-05", "lesson", "audio")
        self.assertEqual(self.actions("video")["lesson"], "make")
        self.put("episodes/scenario/A1-05/script/A1-05-lesson.txt", "Narron: changed\n")
        side = ps.plan(self.root, "A1-05", "video")["sides"]["lesson"]
        self.assertEqual(side["action"], "blocked")
        self.assertIn("audio đã cũ", side["text"])

    def test_redo_needs_the_previous_stage(self):
        self.put("publish/media/A1-05/lesson/long/A1-05-lesson.mp4")
        self.put("publish/media/A1-05/lesson/short/A1-05-lesson.vertical.mp4")
        self.assertEqual(self.actions("video")["lesson"], "skip")
        self.assertEqual(self.actions("video", redo=["lesson"])["lesson"], "blocked")

    def test_verify_covers_the_data_files_and_the_right_id(self):
        names = ["episodes/scenario/A1-05/pair.md", "episodes/scenario/A1-05/video/A1-05-lesson/subs.vi.json", "episodes/scenario/A1-05/video/A1-05-lesson/thumb.json",
                 "episodes/scenario/A1-05/video/A1-05/cues.json", "publish/media/A1-05/podcast/long/link.md"]
        for name in names:
            self.put(name)
        saved = str(self.root / "before.json")
        self.run_main("snapshot", "A1-05", saved)
        self.put("episodes/scenario/A1-05/stamps.json", "{}")
        self.assertEqual(self.run_main("verify", "A1-05", saved)[0], 0)
        for name in names:
            self.put(name, "changed")
        code, text = self.run_main("verify", "A1-05", saved)
        self.assertEqual(code, 1)
        for name in names:
            self.assertIn(name, text)
        self.put("episodes/scenario/A1-06/spec.md")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.run_main("verify", "A1-06", saved)[0], 2)


if __name__ == "__main__":
    unittest.main()
