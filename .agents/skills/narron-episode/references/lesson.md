# Writing the lesson side

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. Read it first. If this file and that spec disagree, the spec wins. The finished example is A1-05: `working-space/episodes/scenario/A1-05/pair.md` and `lesson.md`. Copy their shape, not their sentences.

Paths below are under `{project-root}/working-space/`.

## 1. Pair file: `episodes/scenario/{ID}/pair.md`

Write it before either script. It has these headings, as in the A1-05 file:

- `## Ý chính`: one or two sentences, the Trục of the lesson file.
- `## Câu chung`: 1 to 3 numbered sentences, each `1. Sentence.`. Both scripts say each one word for word. Prefer a sentence that the lesson file locks and the podcast also says unchanged. If the podcast has none, take a podcast sentence that follows the lesson file's rules, and note in the tracking file that it comes from the story.
- `## Phần riêng`: what only the lesson teaches, what only the podcast has.
- `## Việc giao nghe`: what the viewer listens for in the podcast.
- One line `**Đáp án, không đưa vào lesson:**` followed by the whole podcast sentence in backticks, with only the words the viewer has to find inside double quotes (the lesson may not say those words together): `` `"The hotel is in the left."` ``. Without the double quotes the check fails.
- `## Tiêu đề`: a table with both titles, written now, together. Lesson: opens with the grammar words a learner types, ends `Narron English Lesson`. New podcast: opens with the story, then what it teaches, ends `Narron English Podcast`, and names the accent the listener hears with the word accent (Giọng thu in `guest_into.md` when that row exists, otherwise Accent). Fill the podcast title after the guest is written. A podcast that already has `upload.md` keeps its title; if that title contradicts `guest_into.md` (for example the accent), copy it unchanged and tell Narron. Three parts split by ` | ` (`\|` inside the table), 100 characters or fewer, no level, no episode number.
- `## Link YouTube`: a table, `chưa có` for both.

When one side already exists, fill the pair file from it and write only the other:

- Podcast exists: take the shared sentences out of its txt word for word, and choose one listening task yourself: something said aloud there that uses what the lesson teaches, preferably from the middle of the story.
- Lesson exists but no podcast: keep `pair.md` as it is. The new story must say every shared sentence and contain the detail the lesson sends the viewer to hear.

Order in one run: pair file, podcast, lesson, link check.

## 2. Lesson script

Write `episodes/scenario/{ID}/lesson.md`: a table `| # | Lời Narron | Bảng |`, numbered from 1 through the whole file, in the parts below. The Bảng cell says what the board does: viết, vẽ, gạch, lau, để trống.

Then write `episodes/scenario/{ID}/script/{ID}-lesson.txt` from the Lời column: one `Narron: [tag] words` line per row, same words, same order, with delivery tags as in `A1-05-lesson.txt`. A `[pause 3]` line goes right after each question and before its answer.

Rules:

1. Narron only. Easy English. 400 to 550 spoken words.
2. Teach the Trục, at most three points, using only sentences and rules the lesson file locks. The wrong-use section of that file supplies the "be careful" parts.
3. Example first, rule second.
4. The explanation matches the picture. If the point is the table, do not point at the chair.
5. The board writes only words Narron says. The recap is the one place old words come back.
6. Do not tell how the podcast ends. Do not say the answer words.

Grammar lesson (A1 to C2):

| Part | Time | Content |
| --- | --- | --- |
| 1. Problem | 15–20 s | one mix-up, no long greeting |
| 2. Big idea | 15–20 s | one sentence, one picture |
| 3. Two or three points | 100–150 s | example, picture, rule, common mistake |
| 4. Your turn | 40–60 s | three questions, `[pause 3]` after each |
| 5. To the podcast | 15–25 s | the idea again, one thing to listen for |

NS lesson (a way of practising, not grammar): (1) where learners go wrong, (2) the method in two or three steps, on the board, (3) Narron models one short sentence, (4) the viewer does it twice **the way that NS lesson file describes**, (5) one thing to listen for. A method done after the speaker (repeat after a pause) puts the `[pause …]` after the model sentence. A method done at the same time as the speaker (shadowing) puts the `[pause …]` before it, to get ready, and the viewer speaks together with the next turn. Say clearly which one. An NS title opens with the practice words a learner types, such as "Shadowing English". Keep the strength of claim the NS lesson file has; one learner's report is not a general rule. Coaching and linking lines are allowed, but add no claim the file does not support. Tell Narron if the frame does not fit the method.

The figures the board can already draw are in `tools/render/chalk/page/figures.js`. Use those first. They are shared: a new one is added, an existing one is not changed. Name any new figure the script needs when you report.

## 3. Check against the lesson file, item by item

Write `docs/tracking/lesson-{ID}-tracking.md` (model: `docs/tracking/lesson-A1-05-tracking.md`). Go through the lesson file one item at a time, not from memory, and fill two tables:

- missing or wrong: what the file says, what the script lacked, the fix;
- left out on purpose: the item and why.

Also record the files read, the steps taken, the word count, what was not checked, and a `## Bài học cho workflow` table. Fix the script and `txt`, then check again.

## 4. Gate

Run `python3 working-space/tools/status/pair_status.py {ID}`. Run it whichever side you wrote. Continue only when it says `liên kết đạt`; with only one script written it cannot check the link, so say that. Each problem it lists is fixed in the side you wrote in this run. A problem in a side that already existed goes to Narron with a proposed fix; do not edit that side. Then stop for Narron to approve the script.
