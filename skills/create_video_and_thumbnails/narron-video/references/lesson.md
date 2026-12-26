# Lesson video (the chalkboard)

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. All commands run from `{project-root}/working-space`. First time: `npm install` in `tools/render/chalk`.

Needs `episodes/scenario/{ID}/audio/{ID}-lesson.mp3`. Without it, stop and give Narron the recording command (`AGENTS.md`).

The engine, the figures, and the layout are shared, in `tools/render/chalk/`. One lesson adds only data files in `episodes/scenario/{ID}/video/{ID}-lesson/`. The podcast renderer in `tools/render/podcast` is not used here.

## 1. Check the audio, then the word times

Skip this section only when `episodes/scenario/{ID}/stamps.json` has `lesson.audio`: that is written after Narron approves. A `words.json` alone does not mean the audio was approved.

1. Run the word-times command in `AGENTS.md`. It writes `words.json` and prints two things: the script words it did not hear (`guessed`) and everything it `heard`.
2. Compare `heard` with the script line by line, and read every guessed word. A changed, extra, or missing word is a misread line. Names and "I am" / "I'm" are often heard wrong when the voice is right: list them for Narron, do not record them again on your own.
3. For a misread line, delete only that line's wav in `episodes/scenario/{ID}/audio/{ID}-lesson-voicebox-parts/` (the number at the start of its name is the line number), run the recording command again with `--force`, then go back to 1. The other lines are reused. After three tries, stop and tell Narron which line. An mp3 recorded another way has no such folder: tell Narron which line instead.
4. Give Narron the mp3 path, the lines recorded again, and the words to listen for. Stop until Narron has listened and approved.
5. After approval, from `{project-root}`: `python3 working-space/tools/status/pair_status.py record {ID} lesson audio`.

Any new recording needs a new `words.json`, even when the script did not change.

## 2. `board.json`

Model: `episodes/scenario/A2-03/video/A2-03-lesson/board.json`. It is `{"id": "{ID}", "ops": [...]}`, built from the Bảng column of `lesson.md`, in time order. A `line` is the row number in that table. An anchor is `"line:word"`, `"line:word:2"` for the second time the word is said, or `"line:^"` for the first word.

| Op | Fields |
| --- | --- |
| write | `write` (its id), `line`, `text`, `slot`; optional `size` (`"key"` one big word, `"line"` lines under one another, `"cell"` inside a table), `accent: ["in"]`, `from: "word"` (where in the line the writing starts), `over: "id.2"` (put the text over word 2, counted from 0, of an earlier write), `lines: 1` (keep it on one line; the letters get smaller) |
| draw | `draw` (id), `figure`, `at` (anchor), `slot`; optional `dur`, `delay`, `color: "yellow"`. With `on: "id.2"` in place of `slot` it is a mark right above that word |
| strike | `strike: "id.2"` or `"id.1-2"` for a group of words, `id`, `at` |
| underline | `underline: "id.2"` or `"id.1-3"` for a group of words, `id`, `at`; optional `color` |
| erase | `erase: "all"` or a list of ids or `"id.2"`, `at`; optional `keep: [ids]` |
| card | `card: "podcast"`, `at` |

**Every write, draw, strike, and underline has an id that no other step has**, on the whole board and not only until the next wipe. With the same id twice only the last one would be seen, so the check refuses it.

**The last op is always the card.** It draws the podcast card with the ID, and the ID is not spoken: `{"card": "podcast", "at": "31:podcast"}`, after an `erase: "all"`. A board without it does not render.

**A strike, an underline, and an `over` point at a word that is already on the board.** Its anchor is the moment that word is said, or a later word. Count the anchors by hand on the line: in "It is not he is", `is:1` is "It is" and `is:2` is "he is". The render refuses an anchor that comes before the word.

Slots that are ready in both formats. Use these first. The A2-03 board shows nearly all of them at work.

| Use | Slots |
| --- | --- |
| a title above | `t_head`, `size: "line"` |
| full sentences under one another | `row_1` to `row_5`, `size: "line"`; `t_head` stands where `row_1` is, so use one of the two |
| three columns, such as V1 V2 V3 | heads `t3_h1 t3_h2 t3_h3`; rows `t3_a1 t3_a2 t3_a3` to `t3_e1 t3_e2 t3_e3`, `size: "cell"` |
| two columns, such as "say" and "do not say" | heads `c2_hl c2_hr`; rows `c2_l1 c2_r1` to `c2_l5 c2_r5`, `size: "cell"` |
| a signal word and its sentence | `ex_w1 ex_s1` to `ex_w5 ex_s5`, `size: "cell"`, under `t_head` |
| a line cut in two, such as `I have` and `I've` | `pair_l1 pair_r1` to `pair_l5 pair_r5`, `size: "line"` |
| two things people mix up, such as been and gone, for and since | `duo_w1` the word (`"key"`), `duo_p1` a picture or two words, `duo_s1` a sentence; the same with `2` |
| pictures between `t_head` and `row_5` | `pic_c`, or `pic_l` and `pic_r`; `pic_low` is a small one under `row_3` |
| a list of steps that stays while the talk goes on (NS lessons) | `st_1` to `st_3`, `size: "step"`, at most 22 characters each; the room beside it: `wk_1` to `wk_3`, or a picture in `wk_pic` (or two in `wk_l` and `wk_r`) with words in `wk_3` under it. The step the talk is at gets a yellow `underline`; erase that underline when the next step starts |
| a list of things to do, such as "Tomorrow" | `t_head`, then `do_1` to `do_6`, `size: "cell"` |
| a timeline | see below |

Slots that take the same place, in both formats. Never fill two of them at the same time:

| Slot | Stands where | So it can stand with |
| --- | --- | --- |
| `t_head`, `pair_l1` `pair_r1` | `row_1` | everything that is lower |
| `t3_`, `c2_`, `ex_` | rows 2 to 5 | `t_head` |
| `pair_l2` to `pair_l5` | the row with the same number | the other rows, `t_head` |
| `pic_c`, `pic_l`, `pic_r` | rows 2, 3 and 4 | `t_head` and `row_5` |
| `pic_low` | rows 4 and 5 | `t_head`, `row_2`, `row_3` |
| `duo_` | the whole board | nothing else |
| `tl_line` | the whole board down to `row_3` | what the timeline part below names |
| `st_1` to `st_3` | the top (vertical), the left (landscape) | only `wk_` slots: no `t_head`, `row_`, `pair_`, `c2_` |
| `wk_pic`, `wk_l`, `wk_r` | `wk_1` and `wk_2` | `st_` and `wk_3` |
| `do_1` to `do_6` | rows 2 to 5 | `t_head` |

In vertical a `do_` row holds about 26 characters and a `c2_` cell about 12; more makes the letters small or breaks the line. Beside a list of steps write two columns as one line: `words: coffee`.

**A timeline for each use of a tense.** Draw `a203_timeline` in `tl_line`. Then draw one of these in the same slot, in yellow, at the word that says it: `tl_times` (times in a life), `tl_result` (one thing in the past that reaches now), `tl_since` (started, and still going on), `tl_closed` (a time that is over; use it where the lesson says when **not** to use the tense). Labels under the line: `tl_start` for `before`, `tl_now` for `now`. Below them, one of: a picture `tl_pic` with two sentences `tl_say` and `tl_say2`; three short lines `tl_row1` to `tl_row3`; or `row_4` and `row_5`.

One cell is one write. The cells of a two-column table (`c2_`, `pair_`) get letters of one size by themselves: the size its longest cell needs, so keep every cell short. Heads are the only words of a table that may be unspoken; give them the `line` in which the table starts. A table stays on the board until the talk leaves it, so the viewer can copy it.

- `___` in a text is a blank. The answer is a later write with `over`. The blank makes itself as wide as its answer, so three underscores fit any answer, of one word or two.
- Where the voice goes up or down, put the arrow on the word: `{"draw": "u", "figure": "voice_up", "on": "m.1", "at": "17:up", "color": "yellow", "dur": 0.7}`, or `voice_down`. The sentence it stands on is written with `"size": "step", "lines": 1`, so there is room above the word.
- A wrong sentence is written, then struck, and the right one stands beside it (`c2_l1` and `c2_r1`) or on the next row, so the viewer sees both. Or the struck word is erased and the right one written `over` it; when the right word is longer than the wrong one, erase the whole sentence and write it again, or it touches the words beside it (`chalk on chalk`).
- See the figures before you choose: `node tools/render/chalk/figures.mjs episodes/scenario/{ID}/video/{ID}-lesson/out` makes pictures of all of them with their names (add a part of a name to see fewer). Figures that belong together go in the same slot, one after another, at the word that names each: `clock_face` + `hands_615` + `clock_past_quarter`, `road_split` + `map_right` + `map_hotel`, `road_sides` + `side_left`, `house_mid` + `car_front` + `garden_behind`, `table` + `books`, `bag_under`, or `key_on_table`, `street` + `shop`, `box` + `inbox`, `bed` + `sleeper`, `bus` + `rider`. `clock` shows ten past ten and only means time in general: when the line says an hour, draw `clock_face` + `hands_800` (or the `hands_` of that hour).
- Figure names are the keys in `chalk/page/figures.js`. Slot names are the keys of `LAYOUT` in `chalk/page/board.js`. Use the shared slots above first. A missing figure is added to `figures.js`; a new slot needs a rectangle for both formats. Both files are shared by every lesson: only add, never change a figure or a slot that is there. Text and figures stay above the subtitle area.
- No Narron on screen.
- The board writes only words spoken on that line. Numbering, the heads of columns, and the podcast card are the three exceptions. When the Bảng column of `lesson.md` asks for other words, the spoken words win; report the difference.
- `"line:word:2"` works only when the word is said twice in that line. A bad anchor fails the whole render.
- A figure is a square sized by the slot's shorter side, so pick the biggest free slot; small figures on an empty board look unfinished. Figures meant to overlay (bed and sleeper, two rows of beats) use the same slot.
- One word alone is written as it stands inside a sentence: `works`, not `Works.`. A whole sentence has its capital and its full stop.
- **Wipe at the start of a line, `"at": "N:^"`, whenever line N begins with something new on the board.** The voice waits there until the last chalk has stood for one second: that silence is added to the recording later. So a wipe at `^` is never too early for the reader.
- When line N begins with words that put nothing on the board, keep the old board until the word where the new chalk starts: `"at": "N:that word"`. Inside a line the voice does not wait, so the last chalk must be finished one second before. The check names a wrong one under `wiped too soon`; move that wipe to a later word, or to the next `^`.
- A wiped board stays empty for less than three seconds. `board empty: from 38:remember to 39:in` names the word where it gets empty and the word where the next chalk starts: write or draw sooner, or move the wipe to a later word. Start the next chalk within two seconds.
- A text that needs two lines turns by itself after a sentence or a comma, or before the next group of words. Nothing to do for you; with a shorter text it stands on one line and is bigger.
- Wipe only what is finished. A table, a list of steps, or a head stays while the talk is still about it: `"keep": [ids]`, or a list of ids instead of `"all"`.
- One thought on the board at a time. Two to five things stand well; a sixth makes the letters small.
- `accent` colours the word everywhere it stands in the text, with or without a capital. A word that is not in the text is refused. To colour one of two (`don't use the word the`), leave `accent` out and write that one again: `over: "t33.4"`, with `from: "the:2"`.
- `over` on the same word only gives it a colour. Write that word exactly as it stands on the board, with its comma, full stop, and capital letter.

## 3. Check, then ask Narron

1. `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson check` takes seconds: run it after every change. For both formats it must print `early 0`, no words over 0.35 s late, and `none` after `subtitles over chalk`, `chalk on chalk`, `wiped too soon`, and `board empty`; and at the end `all 8 fit`, because a new recording never has the times the board was made with. The only unspoken board words are numbering, the heads of columns, and the podcast card. A line that starts with `board.json:` is a mistake in the file: it names the op, fix that op.
2. `... sheet` in place of `check` makes pictures in the video folder's `out/`: the full board before each wipe, with its line number, twelve on a picture, both formats. **Open every one and look at each board as a viewer who has not read the script.** The check sees writing on writing and a drawing through a word. It does not see: a drawing on a drawing; a picture that does not fit the words, or that tells the answer too early; chalk on the frame; one word far from the word it belongs to; letters much smaller than on the boards beside it; a rule with no example. Fix those, then `check` and `sheet` again.
3. The voice has to wait before some wipes. Once the audio exists, `... holds` prints that silence, such as `{"7": 0.35}`. Record again with `--gaps '{"7": 0.35}' --force` added to the recording command (the lines are reused, only silence is added), run the word-times command again, then `check`. In the workflow stage 2 does this.
4. Cut a clip of about 20 seconds with a write, a drawing, and a strike:
   `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson clip vertical T0 T1`
5. Stop. Give Narron the stills and the clip. Render the full video only after approval, unless Narron already said to finish without stopping. The board is green (the default); do not change the colour.

## 4. Full videos and subtitles

1. `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson full vertical`, then `full landscape`; when only one is missing, only that one. About two minutes each.
2. Run `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson srt`. It writes the English srt. Lesson subtitles are English only: no translated file.
3. Check: video length equals audio length, the last stroke ends before the audio does, both formats printed no overlaps.
4. `python3 working-space/tools/status/pair_status.py record {ID} lesson video` (from `{project-root}`).
5. The renderer puts the finished files in `publish/media/{ID}/lesson/`: `long/{ID}-lesson.mp4`, `long/{ID}-lesson.en.srt`, `short/{ID}-lesson.vertical.mp4`. Stills and clips stay in the video folder's `out/`. Tell Narron both mp4 paths and the srt path, and that watching with sound on a phone is still Narron's check.

The chalk sound is mixed under the voice by the renderer. Leave its level unless Narron asks (`CHALK_DB`, default -36).
