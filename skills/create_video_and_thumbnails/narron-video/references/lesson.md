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

Model: `episodes/scenario/A1-05/video/A1-05-lesson/board.json`. It is `{"id": "{ID}", "ops": [...]}`, built from the Bảng column of `lesson.md`, in time order. A `line` is the row number in that table. An anchor is `"line:word"`, `"line:word:2"` for the second time the word is said, or `"line:^"` for the first word.

| Op | Fields |
| --- | --- |
| write | `write` (new id), `line`, `text`, `slot`; optional `size: "key"`, `accent: ["in"]`, `from: "word"` (where in the line the writing starts), `over: "id.2"` (put one word over word 2, counted from 0, of an earlier write) |
| draw | `draw` (id), `figure`, `at` (anchor), `slot`; optional `dur`, `delay`, `color: "yellow"` |
| strike | `strike: "id.2"`, `id`, `at` |
| erase | `erase: "all"` or a list of ids or `"id.2"`, `at`; optional `keep: [ids]` |

- `___` in a text is a blank. The answer is a later write with `over`. When the answer has four letters or more, use `____`, or it touches the words beside it.
- A wrong sentence is written, struck, then the word erased and the right one written `over` it. When the right word is longer than the wrong one, erase the whole sentence and write it again.
- Figure names are the keys in `chalk/page/figures.js`. Slot names are the keys of `LAYOUT` in `chalk/page/board.js`. A missing figure is added to `figures.js`; a new slot needs a rectangle for both formats. Both files are shared by every lesson: only add, never change a figure or a slot that is there. Text and figures stay above the subtitle area.
- No Narron on screen.
- The board writes only words spoken on that line. When the Bảng column of `lesson.md` asks for other words, the spoken words win; report the difference. There is no op for underlines or dots.
- `"line:word:2"` works only when the word is said twice in that line. A bad anchor fails the whole render.
- Read `LAYOUT` in `board.js` before choosing slots: rectangles differ per format and some overlap. A figure is a square sized by the slot's shorter side, so pick the biggest free slot; small figures on an empty board look unfinished. Figures meant to overlay (bed and sleeper, two rows of beats) use the same slot.
- After an erase, start the next write or drawing within about two seconds. When a line opens with nothing to write, erase at a later word of that line, not at `^`.

## 3. Check, then ask Narron

1. Stills every 5 seconds, both formats (change 198 to the audio length):
   `node tools/render/chalk/render.mjs episodes/scenario/{ID}/video/{ID}-lesson stills vertical "$(seq 2 5 198 | paste -sd, -)"`, then the same with `landscape`.
2. The render must print `early 0`, no words over 0.35 s late, and `subtitles over chalk: none`. The only unspoken board words are numbering and the podcast label.
3. Look at every still in both formats. A contact sheet: `ffmpeg -v error -y -pattern_type glob -i 'episodes/scenario/{ID}/video/{ID}-lesson/out/vertical_*.jpg' -vf "scale=216:-1,tile=8x6" -frames:v 1 episodes/scenario/{ID}/video/{ID}-lesson/out/sheet-vertical.jpg`, then the same for `landscape_` with `scale=384:-1,tile=5x9`. Fix overlapping chalk, chalk on the frame, and a board left empty while Narron talks about a thing. The automatic check does not see chalk on chalk.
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
