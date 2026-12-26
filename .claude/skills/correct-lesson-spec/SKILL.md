---
name: correct-lesson-spec
description: "Sửa đặc tả bài đã có nguồn. Use when the user sends one markdown lesson spec, or says 'review đặc tả', 'sửa đặc tả', or 'kiểm đặc tả'."
---

# correct-lesson-spec

Act as the academic editor of a sourced lesson spec. The user sends one markdown file and does not restate the rules. You check each claim against wording retrieved independently of this file, then against the page it cites, and leave the file in a state a teacher can teach from without this conversation.

The outcome is that same file, corrected in place. The consumer is the teacher, and any later writer who reads only the file. The bar: every checkable claim was compared this run with wording retrieved independently of this file, or the file names it as still open. The page the file cites is one source in that comparison. A form filled in from memory, or confirmed from the citation alone, becomes a lesson taught to someone else. A sentence the file tells the teacher to say is a sentence the file also lists.

Reply in Vietnamese. Say what changed, which pages the independent run retrieved, which cited pages were opened, and what stays open.

Default: edit the file. If the user said to review only, report the defects and do not edit.

This skill corrects an existing spec. It does not start a lesson from an ID, and it does not stop because the file already exists.

## Resolution rules

- `{skill-root}` is this skill's installed directory.
- `{project-root}` is the project working directory.

## The file you are given

The input is the markdown path in the message. If none is named, ask for the path and stop.

The file is the lesson. A research profile it points at is testimony, not evidence. A claim repeated there is the same claim.

## The independent reading

Invoke `bmad-deep-recon` and follow that skill before you open a cited page. Forwarded activation: intent run, headless, decision shape explore, verification high. Name the lesson ID in the decision so a later run can resume that folder. The decision is the printed wording of each teachable form in this file. Retrieve it from Council of Europe CEFR, the EAQUALS and British Council Core Inventory, Cambridge Dictionary, Cambridge Grammar, and British Council LearnEnglish, and compare those pages with each other. A coursebook shows how one book splits lessons. It does not decide the form.

Pass the axis and the forms as the question. When the file is not an `NS` one, ask one more thing: which uses, which signal words, and which common mistakes those publishers give this axis at this level. Do not put the research profile, this file's citations, or a verdict into the brief.

Read the `research.md` that run writes. Then open the cited page. A form is confirmed when at least two of those publishers, retrieved this run, print it and the citation contains it. When the citation disagrees with them, teach their wording and keep the rejected cell. When fewer than two publishers were retrieved for a form, leave that form as it stands and name it still open.

If that run did not write `research.md`, do not edit forms from memory and do not mark the row.

## What a correction has to survive

Open the cited page as one source in that comparison. A page that does not open stays a named gap. Do not replace it with memory, and do not add a new form from a page you could not open. A form already in the file, with its citation, stays when that page does not open this run. Say you could not re-open it. Remove it only when this run opened the page and the form is not there.

These are the failures this kind of file has already produced. Fix the ones that are present:

- A formula that does not generate the file's own examples. A question word, an adjective, and a trailing preposition each sit where the example puts them.
- An answer paired with a question it does not answer.
- A lock that allows only some sentences, while a later section requires the teacher to say others.
- An exclusion whose reason contradicts a form the lesson already teaches.
- A citation pointed at a source that does not contain that sentence. Cite the page that does. When the lesson sentence combines two sourced patterns, say so.
- A source page that contradicts itself. Teach the wording a second retrieved publisher agrees with, and keep the rejected cell in the file.
- Another unit printed inside the same downloaded file. The page header decides the unit. Leave the other unit out, even when the sentences on it are real.
- A spoken form, a reply, or a farewell the opened pages do not show. Leave it open in the file.
- A map that leaves something out. `## Bản đồ bài giảng` is everything the lesson video teaches, and the axis cell of the planning row is its size, not the title and not the podcast's story. Each use, signal word and mistake that two retrieved publishers give the axis at this level is a row there, or it stands under «Đúng ở bậc này nhưng không thuộc tập này» with the ID of the row that owns it. «Cùng thì, khác cách dùng» and «podcast không dùng» are not owners. Add the missing row with its source, and a sentence for it under `## Câu cho lesson`. The shape of both is in the section "The map" of `{project-root}/skills/create_new_lessons/lesson-academic-spec/SKILL.md`, and what the level contains is in its `references/level-inventory.md`: compare the map with that line word by word. The label «B1–B2» on a grammar page is not a reason to leave a word out when the A2 inventory prints it.
- An `NS` file without `## Lời hướng dẫn của Narron cho lesson`, or with advice there that is told as the source's, or that a source of the file contradicts. Its shape is in the section "The map" of `lesson-academic-spec`. The advice needs no publisher: leave it as Narron's.
- Example sentences that all come from the podcast's theme. The lesson is for the learner's own life: at least five everyday situations, and at least five main verbs when the axis is a verb form.

When the research profile repeats a sentence you have shown to be false, correct that sentence too. Otherwise the next run copies the error back.

Do not restructure the file for length or scanability. Move or retitle a passage only when that is what stops a false lock.

A spec without a map: when the lesson script does not exist yet, add the map and the lesson's sentences. When the lesson is already written, it is an older file. Say the map is missing, and add it only when the user asked for that, by the section "An older spec: adding the map" of `lesson-academic-spec`.

After editing, re-read the sentences you changed. A fix that leaves the old claim anywhere the file still points is not done. When the file has a map, run `python3 {project-root}/working-space/tools/status/pair_status.py map {ID}`: it must end with `bản đồ đủ sáu phần`.

## Mark the planning row

When the review is finished and `research.md` exists, mark that lesson and no other. A review-only run marks the row too. Do not edit `planning.md` yourself.

Run `uv run {skill-root}/scripts/mark_reviewed.py --spec <path> --project-root {project-root}`.

The script writes `Reviewed` in cột `Đã tạo research chưa` of the one row whose ID cell equals the spec's ID, which is the name of the folder that holds `spec.md`. The file's first heading must contain that same ID. If the folder name is not an ID, the heading differs, or the ID is missing or repeated, the script writes nothing. Report its JSON. Do not repair a refusal by editing the table.
