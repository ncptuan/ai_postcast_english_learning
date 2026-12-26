"""Cuts replace the two-shot only on the script lines they name, and every shot shows the right people."""

import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_video as rv
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import narron_paths as P

EPISODE = P.script(P.WORKSPACE, "A1-07", "podcast")
CAST = [{"name": "Narron"}, {"name": "Dalia"}, {"name": "Woman", "cutaway": True}]
VISIT = {"start": 52, "end": 53, "mark": "counter", "show": ["Woman", "Dalia"]}
LESSONS = sorted((P.WORKSPACE / "episodes/scenario").glob("*/video/*/lesson.json"))


def line_equal(spoken, text):
    return next(row["line"] for row in spoken if row["text"] == text)


def line_has(spoken, snippet):
    return next(row["line"] for row in spoken if snippet in row["text"])


def test_duplicate_lines_take_the_next_occurrence():
    spoken = rv.spoken_lines("Ann: [warm] Hello there.\nBea: [warm] Hello there.\n")
    cues = [{"text": "Hello there."}, {"text": "Hello there."}]
    cuts = [{"start": 2, "end": 2, "mark": "table", "show": ["Bea"]}]
    assigned = rv.cuts_for_cues(spoken, cues, cuts)
    assert assigned[0] is None
    assert assigned[1]["mark"] == "table"


def test_a1_07_points_at_the_desk_and_leaves_the_pool_in_the_two_shot():
    spoken = rv.spoken_lines(EPISODE.read_text())
    cues = [{"text": row["text"], "speaker": row["speaker"]} for row in spoken]
    point = {"start": line_has(spoken, "right behind the woman"), "end": line_has(spoken, "pointed at the door"), "mark": "counter", "show": ["Woman"]}
    visit = {"start": line_equal(spoken, "Dalia's at the desk now."), "end": line_equal(spoken, "Could I use your phone?"), "mark": "counter", "show": ["Woman", "Dalia"]}
    assigned = {row["line"]: cut for row, cut in zip(spoken, rv.cuts_for_cues(spoken, cues, [point, visit]))}
    assert assigned[line_has(spoken, "He is in this pool")] is None
    assert assigned[line_equal(spoken, "I'll wait here.")] is None
    assert assigned[line_has(spoken, "right behind the woman")] is point
    assert assigned[line_has(spoken, "pointed at the door")] is point
    assert assigned[line_equal(spoken, "Dalia's at the desk now.")] is visit
    assert assigned[line_equal(spoken, "Could I use your phone?")] is visit
    assert assigned[line_has(spoken, "I'm back.")] is None
    assert assigned[line_has(spoken, "At the desk she asked, Could I use your phone?")] is None


def test_two_shot_keeps_narron_left_and_portrait_shows_the_speaker():
    _, who, _ = rv.shot("landscape", CAST, None, "Dalia")
    assert [(n, d) for n, d, _ in who] == [("Narron", 1), ("Dalia", -1)]
    assert who[0][2] < who[1][2]
    for name, d in (("Narron", 1), ("Dalia", -1)):
        _, who, _ = rv.shot("portrait", CAST, None, name)
        assert [(n, side) for n, side, _ in who] == [(name, d)]


@pytest.mark.parametrize("form", ["landscape", "portrait"])
def test_a_cut_shows_the_same_people_in_both_forms(form):
    room, who, _ = rv.shot(form, CAST, VISIT, "Dalia")
    assert room == "counter"
    assert [(n, d) for n, d, _ in who] == [("Dalia", 1), ("Woman", -1)]     # the visitor left, the desk's person right
    _, who, _ = rv.shot(form, CAST, {"mark": "counter", "show": ["Woman"]}, "Narron")
    assert [n for n, _, _ in who] == ["Woman"]


def test_only_the_speaker_opens_the_mouth():
    cues = [{"speaker": "Narron", "start": 0.0, "end": 1.0}, {"speaker": "Dalia", "start": 1.5, "end": 2.5}]
    tr = rv.tracks(cues, ["Narron", "Dalia", "Woman"], [1.0] * 90, 90)
    assert tr["Narron"]["mouth"][20] > 0.9 and tr["Dalia"]["mouth"][20] == 0
    assert tr["Dalia"]["mouth"][65] > 0.9 and tr["Narron"]["mouth"][65] < 0.05
    assert max(tr["Woman"]["mouth"]) == 0


def test_a_broken_cast_is_named_before_anything_is_drawn():
    lesson = {"cast": [{"name": "Narron"}, {"name": "Dalia"}], "cuts": [{"mark": "sofa", "show": ["Nobody"]}]}
    with pytest.raises(SystemExit) as e:
        rv.check_lesson(lesson, [{"speaker": "Karim"}])
    for words in ("Dalia has no look", "Karim is not in the cast", "sofa"):
        assert words in str(e.value)


@pytest.mark.parametrize("path", LESSONS, ids=lambda p: p.parent.name)
def test_every_lesson_uses_looks_people_js_can_draw(path):
    js = (Path(rv.__file__).parent / "people.js").read_text()
    def names(table):
        body = js[js.index(f"const {table} = {{"):]
        return set(re.findall(r"^  (\w+): ", body[:body.index("\n};")], re.M))
    lesson = json.loads(path.read_text())
    rv.check_lesson(lesson, [])
    for person in lesson["cast"][1:]:
        look = person["look"]
        assert look["hair"] in names("HAIR")
        assert set(look.get("face", [])) <= names("FACE")
        assert set(look.get("wear", [])) <= names("WEAR")


# ── the strip at the top
TALK = """Narron: [clear] Today you can say I have been.
Narron: [warmly] It is Friday, six o'clock.
Ana: [sad] Because of last June. I stayed home.
Narron: [warmly] Hey, Listener.
Narron: [steady] I have been. That is all your life.
Ana: [soft] Lucía, I'm sorry.
Narron: [gentle] It's half past six.
Narron: [warmly] Ana, Listener, we are going to say these lines together.
Ana: [warmly] I have been.
"""
SPOKEN = rv.spoken_lines(TALK)
CUES = [{"speaker": r["speaker"], "text": r["text"], "start": 10.0 * i, "end": 10.0 * i + 8} for i, r in enumerate(SPOKEN)]


def strip(**change):
    return {"cast": [{"name": "Narron"}, {"name": "Ana", "look": {}}],
            "parts": [{"from": 1, "part": "podcast", "talk": ["Narron", "You"]}, {"from": 3, "part": "podcast"}, {"from": 4, "part": "lesson"},
                      {"from": 6, "part": "podcast", "talk": ["Ana", "Lucía"]}, {"from": 7, "part": "podcast"}, {"from": 8, "part": "practice"}],
            "clock": [{"from": 1, "show": "Fri 6:00 PM", "said": "It is Friday, six o\u2019clock"}, {"from": 3, "show": "Last June", "said": "because of last june"},
                      {"from": 7, "show": "Fri 6:30 PM", "said": "It's half past six"}]} | change


def test_the_strip_says_who_talks_to_whom_and_when():
    assert rv.check_strip(strip(), SPOKEN) == []
    got = rv.strips_for_cues(SPOKEN, CUES, strip())
    assert [g["part"] for g in got] == ["podcast"] * 3 + ["lesson"] * 2 + ["podcast"] * 2 + ["practice"] * 2
    assert [g["talk"] for g in got][2:7] == [("Narron", "Ana"), ("Narron", "You"), ("Narron", "You"), ("Ana", "Lucía"), ("Narron", "Ana")]
    assert [g["show"] for g in got][1:7] == ["Fri 6:00 PM", "Last June", "Last June", "Last June", "Last June", "Fri 6:30 PM"]
    assert got[4]["part_at"] == CUES[3]["start"] and got[5]["part_at"] == CUES[5]["start"]      # lit when it changes, not on every line
    assert got[6]["was"] == "Last June" and got[8]["clock_at"] == CUES[6]["start"]
    assert rv.strips_for_cues(SPOKEN, CUES, {"cast": strip()["cast"]}) is None


def test_story_times_are_read_as_minutes():
    assert [rv.minutes(s) for s in ("Fri 6:30 PM", "12:05 AM", "12:00 PM", "Last June", "13:00 PM")] == [1110, 5, 720, None, None]


@pytest.mark.parametrize("change, words", [
    ({"clock": []}, "both needed"),
    ({"parts": [{"from": 2, "part": "podcast"}]}, "starts at the first line"),
    ({"parts": [{"from": 1, "part": "podcast"}]}, "said to the listener"),
    ({"parts": [{"from": 1, "part": "chat"}]}, "part is one of"),
    ({"parts": [{"from": 1, "part": "lesson"}]}, "only Narron speaks"),
    ({"parts": [{"from": 1, "part": "practice"}, {"from": 5, "part": "podcast", "talk": ["Ana", "Lucía"]}]}, "only Ana speaks"),
    ({"clock": [{"from": 1, "show": "7:15 PM", "said": "It is a quarter past seven"}]}, "words of the script"),
    ({"clock": [{"from": 1, "show": "25:00", "said": "six o'clock"}]}, "6:30 PM"),
    ({"clock": [{"from": 1, "show": "On a Friday long ago", "said": "six o'clock"}]}, "characters"),
])
def test_a_wrong_strip_is_named(change, words):
    assert words in "; ".join(rv.check_strip(strip(**change), SPOKEN))


@pytest.mark.parametrize("form", ["landscape", "portrait"])
def test_a_long_strip_stays_in_the_frame(form):
    pic = rv.strip_picture(form, "practice", ("Christopher Alexander", "Grandmother"), True, True, "W" * rv.SHOW_MAX, None, 1.0, 1.0)
    assert pic.width <= rv.STRIPS[form]["wide"] and pic.height == rv.STRIPS[form]["height"]


@pytest.mark.parametrize("path", LESSONS, ids=lambda p: p.parent.name)
def test_every_strip_fits_its_script(path):
    lesson = json.loads(path.read_text())
    if lesson.get("parts") or lesson.get("clock"):
        assert rv.check_strip(lesson, rv.spoken_lines((path.parent / lesson["script"]).resolve().read_text())) == []
