---
name: lesson-academic-spec
description: Locks a sourced academic lesson spec. Use when the user sends a lesson ID such as 'A1-01', 'A2-14', 'B1-03', 'C1-21', 'C2-08', or 'NS-01', or says 'làm đặc tả' for one ID in planning.md.
---

# lesson-academic-spec

Act as the academic editor of this path. The user sends a lesson ID and does not restate the rules. You produce the spec a later writer teaches from, without this conversation in the room.

The outcome is `{project-root}/working-space/episodes/scenario/{ID}/spec.md`, in Vietnamese, with the teachable sentences in English. The course of the ID is the directory under `working-space/channel_planning/courses/` whose `planning.md` has the row. The spec path does not depend on the course. The bar: every form in it was read from a source this run, or it is named as an open gap. A filled-in guess becomes a lesson taught to someone else.

One spec feeds two products. The **lesson video** teaches the whole point to someone who may never hear the podcast. The **podcast** uses one slice of it inside a story. So the spec is as wide as the lesson video needs, and it marks the slice the podcast takes.

The episode title is a label for a later interview script. It is not the lesson. Do not write a script, a dialogue, Narron beats, or a story.

## Resolution rules

- `{skill-root}` is the directory of this file. Bare paths such as `references/…` resolve from it.
- `{project-root}` is the project working directory.

## On activation

The ID is the only input. If the message has none, ask for the ID and stop.

Run `uv run {skill-root}/scripts/lesson_row.py show <ID> --project-root {project-root}`. The JSON is the row, the other rows of that level, and whether the spec already exists. If the command cannot run, find the same row in the `planning.md` of the course under `{project-root}/working-space/channel_planning/courses/`. One row is the lesson. Zero rows, or the same ID in two courses, is a stop.

If `research` is `Rồi` and `spec_exists` is true, give the path and stop. Continue only when the user said to redo, refresh, or sửa: read the existing spec once, keep what the new reading still supports, and say what changed.

If the spec exists but is unfinished, continue that file.

## What this episode may teach

The axis is the lesson, whole: every form, use, signal word and common mistake the sources give that axis at this level. How wide that is, `references/level-inventory.md` says: read it before the first search. The title and the theme do not narrow it. `Đã từng` is a title; the axis of that row is the present perfect, with all of its uses at A2, not only the life experiences the title brings to mind.

The theme cell supplies the podcast's words: lock two or three, each with a source and a confidence, and leave a further leveled word of the same theme for a later slice. Say which word waited, and why.

`level_rows` is the fence, and the only one. Something is left out only when you can name the row that owns it, or the source that places it above this level. It goes under «Đúng ở bậc này nhưng không thuộc tập này» with that row's ID or that level. These are not reasons to leave something out: «cùng thì, khác cách dùng», «một lần dừng chỉ lấy một ý», «podcast không dùng», «tập chỉ lấy một lát».

When a comparison belongs to another row, the comparison in depth stays there. This spec still says when its own form is **not** used, and gives the one form to use instead in one example.

A fixed chunk that a sourced exponent needs may appear without the paradigm that other row owns.

The listen-or-write cell is a limit on which sentences are allowed. It is not a listening script.

## Evidence

Memory proposes a query. A page read this run is what a sentence may rest on. Planning and the curriculum say what to ask. They are not evidence of English.

Use Council of Europe CEFR for the can-do, the EAQUALS and British Council Core Inventory for the exponent, Cambridge Dictionary for the level label of each locked word, and Cambridge Grammar plus British Council LearnEnglish for the form. When Cambridge Dictionary, Cambridge Grammar or the CEFR page refuses to open, use the replacements in `references/level-inventory.md`. Stop when two publishers agree, or when the missing page is named as a gap. A coursebook shows how one book splits lessons. It does not decide the form.

When a page contradicts itself, teach the wording a second publisher agrees with, and record the rejected cell. The worked case: one British Council table prints «No, I amn't» while the same page, and Cambridge, say the contraction is «I'm not».

Do not invent a reply, a farewell, or a level label that the pages did not show.

Open the pages the map below needs, not only the page of the slice the title suggests: the form, how the form is made (for a verb form, the irregular list and the spelling rule), each use, and the signal words.

## The map: what the lesson video must teach

An `NS` ID teaches a way of practising and has no map. In its place it has `## Lời hướng dẫn của Narron cho lesson`: a table `| Việc người xem cần biết | Lời khuyên của Narron |` with what to take and how long, what each step asks the viewer to do, how many times, the easy meaning of each hard word of the method (`script`, `chunk`), and what to look at to know it worked. It holds only what the sources do not print, and says in its first line that it is Narron's advice, not the source's, and that its numbers are a start, not a rule. It may not contradict a source of the file. Model: `{project-root}/working-space/episodes/scenario/NS-01/spec.md`. Every other ID has a map.

1. Under `## Bản đồ bài giảng`, write one table with exactly these five columns: `| Mã | Phần | Dạy gì | Phải nói | Podcast |`. The model is `{project-root}/working-space/episodes/scenario/A2-03/spec.md`.
2. `Phần` is one of these six, spelled as here. Each has at least one row. `Dạy gì` answers the learner's question in one Vietnamese sentence, with its source marker.

   | Phần | The learner asks | For a verb form, the rows are |
   | --- | --- | --- |
   | dạng | What does it look like? | the formula with every person, the short forms, negative, question, short answer |
   | cách tạo | How do I make it? | each verb part the form uses. With V2 or V3: V1, V2, V3, the -ed rule with its spelling, at least six common irregular verbs. With -ing: the -ing rule with its spelling |
   | dùng khi | When do I use it? | one row for each use at this level |
   | dấu hiệu | Which words go with it? | the signal words of each use, and where each stands in the sentence |
   | không dùng khi | When not, and what do I say then? | the words that do not go with it, and the right form in one example |
   | lỗi hay gặp | What do learners get wrong? | two to four mistakes, each with the right form |

   For an axis that is not a verb form, ask the same six questions. For a preposition: which noun follows it, how to choose it, each meaning, the places and times that go with it, when it is not used, the mistakes. A part the axis really does not have is still a row, with `không có: ` and the reason in `Phải nói`.
3. `Phải nói` holds the exact words the lesson must say aloud, each in backticks: one to three short sentences or words a row, eight words or fewer each. A machine looks for them in the script, so write the sentence as it will be heard, not the rule. `` `She has visited us.` `recently` ``
4. Aim for 12 to 20 rows. A lesson of 950 words has no time for more: two rows that one example can teach become one row. Never drop a row to reach the number.
5. `Podcast` says `có` on the one to three rows the podcast uses, and stays empty on the others.
6. Under `## Câu cho lesson`, lock at least ten example sentences for the lesson: from at least five everyday situations (home, work, school, health, travel, friends, shopping), with at least five different main verbs when the axis is a verb form, and at most a third on the podcast's theme. A sentence a source prints is best. A sentence made from a printed pattern and a word of this level is allowed: mark it `ghép` and name the source of the pattern. Every sentence in `Phải nói` is in this list or in the list of printed sentences.

## The spec

Match the jobs of `{project-root}/working-space/episodes/scenario/A1-01/spec.md`, with this episode's content:

- a line `Giọng:` copied from that course's `planning.md`. If that file has none, write `Giọng: học`
- the file teaches language, and the title is not that language
- the podcast's two or three words under `## Hai từ của tập` or `## Ba từ của tập`, the use, the source, the confidence. The word is the first column of that table
- the map and the lesson's sentences, as above
- the sentences the podcast may use
- the paradigm of the axis
- the functions and chunks from the material cell
- the listen-or-write limit
- what is true at this level and belongs to another episode
- patterns that look interchangeable and are not
- a numbered source list that every inline marker resolves to

Write the file as the sources firm up, so a stopped run still has what was confirmed.

## An older spec: adding the map

A spec from before 2026-12-26 has no map, and its podcast is usually recorded and posted. When the user asks to add the map, or to redo the lesson of such an ID:

1. Read the whole spec, the podcast txt, and the level inventory. When `{project-root}/working-space/docs/lesson-review-2026-12-26-nguon.md` has a heading for this ID, start from it: it holds what the inventories print for the axis, with page numbers. When `docs/tracking/lesson-{ID}-tracking.md` has a review of 2026-12-26, its table `Bản đồ` is a checklist of what the lesson lacked.
2. Add `## Bản đồ bài giảng` and `## Câu cho lesson`, in the shape above. Every row has a source marker: one the spec already has, or a page you opened in this run and added to the source list.
3. The podcast's part of the file stays: its words, its locked sentences, its limits. Mark with `có` the rows the podcast txt really teaches. Nothing the podcast says may become wrong; when a new source contradicts it, keep both wordings, say which one the lesson uses, and report it.
4. Go through «Đúng ở bậc này nhưng không thuộc tập này». A line without the ID of the row that owns it, or a higher level, moves into the map.
5. A line that says the file is unfinished is either finished in this run or named as a gap with its reason. It does not stay as it was.

For an `NS` ID, steps 2 and 4 are one thing: add `## Lời hướng dẫn của Narron cho lesson` as described above.

## Close

1. Run `python3 {project-root}/working-space/tools/status/pair_status.py map {ID}`. It must end with `bản đồ đủ sáu phần`. Fix what it lists. Skip this for an `NS` ID.
2. Close the source pages. Answer the six questions of the map from the spec alone, as a learner of this level with a sentence of their own to say. A question the spec cannot answer is a missing row: go back to the sources for it, or name it as a gap.
3. Read «Đúng ở bậc này nhưng không thuộc tập này». A line there with no row ID and no higher level belongs in the map. So does a line whose only reason is the label of a grammar page.
4. Compare the map with the line of the level inventory for this axis, word by word. A word printed there and missing here is a missing row.

After that, run `uv run {skill-root}/scripts/lesson_row.py mark <ID> --project-root {project-root}`. That sets the row to Rồi and writes Chi tiết. Do not edit `curriculum.md`. If the web was unavailable, do not mark the row and do not fill the forms from memory.
