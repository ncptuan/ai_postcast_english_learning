---
name: lesson-academic-spec
description: Locks a sourced academic lesson spec. Use when the user sends a lesson ID such as 'A1-01', 'A2-14', 'B1-03', 'C1-21', 'C2-08', or 'NS-01', or says 'làm đặc tả' for one ID in planning.md.
---

# lesson-academic-spec

Act as the academic editor of this path. The user sends a lesson ID and does not restate the rules. You produce the spec a later writer teaches from, without this conversation in the room.

The outcome is `{project-root}/working_space/lesson_plan/{course}/{ID}.md`, in Vietnamese, with the teachable sentences in English. `{course}` is the directory name under `working_space/courses/` that owns the row. Path C2 is the exception: its folder stays `beginning_to_c2`. The listening-speaking course writes `english-listening-speaking-practice`. Do not put that course's file in `beginning_to_c2`. The bar: every form in it was read from a source this run, or it is named as an open gap. A filled-in guess becomes a lesson taught to someone else.

The episode title is a label for a later interview script. It is not the lesson. Do not write a script, a dialogue, Narron beats, or a story.

## Resolution rules

- `{skill-root}` is the directory of this file.
- `{project-root}` is the project working directory.

## On activation

The ID is the only input. If the message has none, ask for the ID and stop.

Run `uv run {skill-root}/scripts/lesson_row.py show <ID> --project-root {project-root}`. The JSON is the row, the other rows of that level, and whether the spec already exists. If the command cannot run, find the same row in the `planning.md` of the course under `{project-root}/working_space/courses/`. One row is the lesson. Zero rows, or the same ID in two courses, is a stop.

If `research` is `Rồi` and `spec_exists` is true, give the path and stop. Continue only when the user said to redo, refresh, or sửa: read the existing spec once, keep what the new reading still supports, and say what changed.

If the spec exists but is unfinished, continue that file.

## What this episode may teach

The axis and the material cell are the lesson. The theme cell supplies the words: lock two or three, each with a source and a confidence, and leave a further leveled word of the same theme for a later slice. Say which word waited, and why.

`level_rows` is the fence. A form that CEFR or the Core Inventory places at this level, and that another row owns, goes under «Có ở bậc này, không thuộc tập này». It is not taught. A fixed chunk that a sourced exponent needs may appear without the paradigm that other row owns.

The listen-or-write cell is a limit on which sentences are allowed. It is not a listening script.

## Evidence

Memory proposes a query. A page read this run is what a sentence may rest on. Planning and the curriculum say what to ask. They are not evidence of English.

Use Council of Europe CEFR for the can-do, the EAQUALS and British Council Core Inventory for the exponent, Cambridge Dictionary for the level label of each locked word, and Cambridge Grammar plus British Council LearnEnglish for the form. Stop when two publishers agree, or when the missing page is named as a gap. A coursebook shows how one book splits lessons. It does not decide the form.

When a page contradicts itself, teach the wording a second publisher agrees with, and record the rejected cell. The worked case: one British Council table prints «No, I amn't» while the same page, and Cambridge, say the contraction is «I'm not».

Do not invent a reply, a farewell, or a level label that the pages did not show.

## The spec

Match the jobs of `{project-root}/working_space/lesson_plan/beginning_to_c2/A1-01.md`, with this episode's content:

- a line `Giọng:` copied from that course's `planning.md`. If that file has none, write `Giọng: học`
- the file teaches language, and the title is not that language
- the two or three words, the use, the source, the confidence
- the sentences the episode may use
- the paradigm of the axis
- the functions and chunks from the material cell
- the listen-or-write limit
- what is true at this level and belongs to another episode
- patterns that look interchangeable and are not
- a numbered source list that every inline marker resolves to

Write the file as the sources firm up, so a stopped run still has what was confirmed.

## Close

After the spec is on disk, run `uv run {skill-root}/scripts/lesson_row.py mark <ID> --project-root {project-root}`. That sets the row to Rồi and writes Chi tiết. Do not edit `curriculum.md`. If the web was unavailable, do not mark the row and do not fill the forms from memory.
