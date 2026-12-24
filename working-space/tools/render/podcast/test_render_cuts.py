"""Cuts replace the two-shot only on the script lines they name."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_video as rv
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import narron_paths as P

EPISODE = P.script(P.WORKSPACE, "A1-07", "podcast")
CAST = [
    {"name": "Narron", "cutaway": False},
    {"name": "Dalia", "cutaway": False},
    {"name": "Woman", "cutaway": True},
]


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
    point = {
        "start": line_has(spoken, "right behind the woman"),
        "end": line_has(spoken, "pointed at the door"),
        "mark": "counter",
        "show": ["Woman"],
    }
    visit = {
        "start": line_equal(spoken, "Dalia's at the desk now."),
        "end": line_equal(spoken, "Could I use your phone?"),
        "mark": "counter",
        "show": ["Woman", "Dalia"],
    }
    assigned = {
        row["line"]: cut
        for row, cut in zip(spoken, rv.cuts_for_cues(spoken, cues, [point, visit]))
    }
    assert assigned[line_has(spoken, "He is in this pool")] is None
    assert assigned[line_equal(spoken, "I'll wait here.")] is None
    assert assigned[line_has(spoken, "right behind the woman")] is point
    assert assigned[line_has(spoken, "pointed at the door")] is point
    assert assigned[line_equal(spoken, "Dalia's at the desk now.")] is visit
    assert assigned[line_equal(spoken, "Could I use your phone?")] is visit
    assert assigned[line_has(spoken, "I'm back.")] is None
    recall = line_has(spoken, "At the desk she asked, Could I use your phone?")
    assert assigned[recall] is None


def test_counter_puts_the_bystander_behind_the_block_and_the_guest_in_front():
    ops = rv.cut_plan(CAST, {"mark": "counter", "show": ["Woman", "Dalia"]}, "landscape")
    kinds = [op[0] for op in ops]
    assert kinds == ["person", "block", "person"]
    assert ops[0][1] == "Woman"
    assert ops[2][1] == "Dalia"


def test_table_draws_the_block_then_the_person():
    ops = rv.cut_plan(CAST, {"mark": "table", "show": ["Woman"]}, "landscape")
    assert ops[0][0] == "block"
    assert ops[1][1] == "Woman"


def test_missing_show_keeps_the_two_shot():
    assert rv.cut_plan(CAST, {"mark": "counter", "show": ["Nobody"]}, "landscape") is None


def test_counter_hides_the_legs_and_keeps_a_silent_mouth_closed():
    from PIL import Image

    tall = 200
    woman_rest = Image.new("RGBA", (30, tall), (220, 40, 40, 255))
    woman_talk = Image.new("RGBA", (30, tall), (40, 180, 40, 255))
    guest = Image.new("RGBA", (30, tall), (40, 40, 220, 255))
    sprites = {
        ("Woman", "rest"): woman_rest,
        ("Woman", "talk"): woman_talk,
        ("Dalia", "rest"): guest,
        ("Dalia", "talk"): guest,
    }
    ops = rv.cut_plan(CAST, {"mark": "counter", "show": ["Woman"]}, "landscape")
    img = Image.new("RGB", (1280, 720), (243, 236, 223))
    rv.paint_cut(img, sprites, ops, lambda v: v, True, "Narron", True, 0, 0, 0)
    # Feet sit at 512. The head is above the counter; the counter covers the legs.
    assert img.getpixel((660, 340)) == (220, 40, 40)
    assert img.getpixel((660, 420)) == rv.COUNTER
