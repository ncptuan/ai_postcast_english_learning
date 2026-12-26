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
| write | `write` (new id), `line`, `text`, `slot`; optional `size` (`"key"` one big word, `"line"` lines under one another, `"cell"` inside a table), `accent: ["in"]`, `from: "word"` (where in the line the writing starts), `over: "id.2"` (put one word over word 2, counted from 0, of an earlier write) |
| draw | `draw` (id), `figure`, `at` (anchor), `slot`; optional `dur`, `delay`, `color: "yellow"` |
| strike | `strike: "id.2"` or `"id.1-2"` for a group of words, `id`, `at` |
| underline | `underline: "id.2"` or `"id.1-3"` for a group of words, `id`, `at`; optional `color` |
| erase | `erase: "all"` or a list of ids or `"id.2"`, `at`; optional `keep: [ids]` |
| card | `card: "podcast"`, `at` |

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
| a timeline | see below |

**A timeline for each use of a tense.** Draw `a203_timeline` in `tl_line`. Then draw one of these in the same slot, in yellow, at the word that says it: `tl_times` (times in a life), `tl_result` (one thing in the past that reaches now), `tl_since` (started, and still going on), `tl_closed` (a time that is over; use it where the lesson says when **not** to use the tense). Labels under the line: `tl_start` for `before`, `tl_now` for `now`. Below them, one of: a picture `tl_pic` with two sentences `tl_say` and `tl_say2`; three short lines `tl_row1` to `tl_row3`; or `row_4` and `row_5`.

One cell is one write. Heads are the only words of a table that may be unspoken; give them the `line` in which the table starts. A table stays on the board until the talk leaves it, so the viewer can copy it.

- `___` in a text is a blank. The answer is a later write with `over`. When the answer has four letters or more, use `____`, or it touches the words beside it.
- A wrong sentence is written, then struck, and the right one stands beside it (`c2_l1` and `c2_r1`) or on the next row, so the viewer sees both. Or the struck word is erased and the right one written `over` it; when the right word is longer than the wrong one, erase the whole sentence and write it again.
- Figure names are the keys in `chalk/page/figures.js`. Slot names are the keys of `LAYOUT` in `chalk/page/board.js`. Use the shared slots above first. A missing figure is added to `figures.js`; a new slot needs a rectangle for both formats. Both files are shared by every lesson: only add, never change a figure or a slot that is there. Text and figures stay above the subtitle area.
- No Narron on screen.
- The board writes only words spoken on that line. Numbering, the heads of columns, and the podcast card are the three exceptions. When the Bảng column of `lesson.md` asks for other words, the spoken words win; report the difference.
- `"line:word:2"` works only when the word is said twice in that line. A bad anchor fails the whole render.
- Read `LAYOUT` in `board.js` before choosing slots: rectangles differ per format and some overlap. A figure is a square sized by the slot's shorter side, so pick the biggest free slot; small figures on an empty board look unfinished. Figures meant to overlay (bed and sleeper, two rows of beats) use the same slot.
- After an erase, start the next write or drawing within about two seconds. When a line opens with nothing to write, erase at a later word of that line, not at `^`.
- `^` wipes 0.4 s before the line starts. When the last word before it is still being written, the wipe waits by itself, up to 0.8 s, so do not move an anchor for that. Earlier than that the render stops and names the id it cuts: erase at a later word.

## 3. Check, then ask Narron

1. Stills every 5 seconds, both formats (change 198 to the audio length):
   `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson stills vertical "$(seq 2 5 198 | paste -sd, -)"`, then the same with `landscape`.
2. The render must print `early 0`, no words over 0.35 s late, `subtitles over chalk: none`, and `chalk on chalk: none`. The only unspoken board words are numbering, the heads of columns, and the podcast card. A line that starts with `board.json:` is a mistake in the file: it names the op, fix that op.
   Then `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson speeds`. It reads the script faster and slower in eight ways and must print `all 8 fit`: a new recording never has the times the board was made with. It names what breaks; move that op to a later word.
3. Look at every still in both formats. A contact sheet: `ffmpeg -v error -y -pattern_type glob -i 'episodes/scenario/{ID}/video/{ID}-lesson/out/vertical_*.jpg' -vf "scale=216:-1,tile=8x6" -frames:v 1 episodes/scenario/{ID}/video/{ID}-lesson/out/sheet-vertical.jpg`, then the same for `landscape_` with `scale=384:-1,tile=5x9`. Fix overlapping chalk, chalk on the frame, and a board left empty while Narron talks about a thing. The automatic check sees writing on writing and a drawing through a word. It does not see a drawing on a drawing, or a picture that does not fit the words.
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
