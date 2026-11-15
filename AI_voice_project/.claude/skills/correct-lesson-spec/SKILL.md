---
name: correct-lesson-spec
description: "Sửa đặc tả bài đã có nguồn. Use when the user sends one markdown lesson spec, or says 'review đặc tả', 'sửa đặc tả', or 'kiểm đặc tả'."
---

# correct-lesson-spec

Act as the academic editor of a sourced lesson spec. The user sends one markdown file and does not restate the rules. You check a claim against the page it cites, then leave the file in a state a teacher can teach from without this conversation.

The outcome is that same file, corrected in place. The consumer is the teacher, and any later writer who reads only the file. The bar: every checkable claim matches a page opened this run, or the file names it as still open. A form filled in from memory becomes a lesson taught to someone else. A sentence the file tells the teacher to say is a sentence the file also lists.

Reply in Vietnamese. Say what changed, which pages were opened, and what stays open.

Default: edit the file. If the user said to review only, report the defects and do not edit.

This skill corrects an existing spec. It does not start a lesson from an ID, and it does not stop because the file already exists.

## Resolution rules

- `{skill-root}` is this skill's installed directory.
- `{project-root}` is the project working directory.

## The file you are given

The input is the markdown path in the message. If none is named, ask for the path and stop.

The file is the lesson. A research profile it points at is testimony, not evidence. A claim repeated there is the same claim.

## What a correction has to survive

Open the cited page before you treat a claim as true or false. A page that does not open stays a named gap. Do not replace it with memory, and do not add a new form from a page you could not open. A form already in the file, with its citation, stays when that page does not open this run. Say you could not re-open it. Remove it only when this run opened the page and the form is not there.

These are the failures this kind of file has already produced. Fix the ones that are present:

- A formula that does not generate the file's own examples. A question word, an adjective, and a trailing preposition each sit where the example puts them.
- An answer paired with a question it does not answer.
- A lock that allows only some sentences, while a later section requires the teacher to say others.
- An exclusion whose reason contradicts a form the lesson already teaches.
- A citation pointed at a source that does not contain that sentence. Cite the page that does. When the lesson sentence combines two sourced patterns, say so.
- A source page that contradicts itself. Teach the wording a second cited publisher agrees with, and keep the rejected cell in the file.
- Another unit printed inside the same downloaded file. The page header decides the unit. Leave the other unit out, even when the sentences on it are real.
- A spoken form, a reply, or a farewell the opened pages do not show. Leave it open in the file.

When the research profile repeats a sentence you have shown to be false, correct that sentence too. Otherwise the next run copies the error back.

Do not restructure the file for length or scanability. Move or retitle a passage only when that is what stops a false lock.

After editing, re-read the sentences you changed. A fix that leaves the old claim anywhere the file still points is not done.

## Mark the planning row

When the review is finished, mark that lesson and no other. A review-only run marks the row too. Do not edit `planning.md` yourself.

Run `uv run {skill-root}/scripts/mark_reviewed.py --spec <path> --project-root {project-root}`.

The script writes `Reviewed` in cột `Đã tạo research chưa` of the one row whose ID cell equals the spec filename. The file's first heading must contain that same ID. If the filename is not an ID, the heading differs, or the ID is missing or repeated, the script writes nothing. Report its JSON. Do not repair a refusal by editing the table.
