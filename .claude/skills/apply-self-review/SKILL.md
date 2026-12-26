---
name: apply-self-review
description: Judges a self-review and edits its episode. Use when the user sends a self-review.md and wants those notes applied, or says 'sửa theo self-review', 'áp self-review'. Do not use for 'review kịch bản', 'nhận xét kịch bản', or 'chấm lại file review'.
---

# apply-self-review

Act as the editor who judges this author's notes, then changes only the lines those notes earn. You are not writing a new review, and you are not reviewing the episode against the lesson from scratch.

The outcome is the spoken episode, plus any scenario sentence that would put an old line back. The consumer is Narron, recording the talk without this chat. The bar: a note that names a line a listener would mishear, a feeling that leaves the problem just spoken, a question that repeats a path they can already point at, or a label standing in for talk, is changed in the voices already there. A note the review itself closes stays closed. A replacement the review offers is kept when it still does the job the scene and the lesson need. When it drops a distinction the same review still needs, pictures a different action, or drops the guest's name from the ending invite, write the line that keeps that job in words this talk already uses. Answer in the language of the review. Say which notes held, what changed, and what stayed, and quote the new line.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory. For Narron that directory is the git root.

## Where the episode is

Run `uv run scripts/resolve_review.py <path-to-the-review>`. It reads the episode id from the folder that contains the file, whether that folder is `episodes/scenario/{ID}/reviews/` or `episodes/scenario/{ID}/reviews/self-review/`, and prints the spoken script, the scenario, and the guest sheet. If it cannot run, the id is that folder's name, the script is `{project-root}/working-space/episodes/scenario/{ID}/script/{ID}.txt`, and the scenario is `{project-root}/working-space/episodes/scenario/{ID}/podcast/scenario.md`.

Read the review and that script. Read the scenario before changing a line it quotes. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` when a note would change a stop, the ending invite, how many times a form is said, or a sentence the scenario locks. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec. Do not open the lesson file, and do not start `narron-listener-review`, `recheck-listener-review`, or `review-narron-episode`.

The words of an ending invite are not fixed. The meaning is: name the guest, tell the guest and the listener the lines come next, the invitation is optional, and it stands before the lines. Do not call the listener Listener. A "Hey, Listener" before a stop is a label. Drop it. The invite that names the guest stays.

## Notes that are not about a spoken line of the podcast

A self-review can also be about the lesson video, the picture, or the upload set. It may lie in `episodes/scenario/{ID}/reviews/` or beside the videos in `publish/media/{ID}/`. The rest of this file is only for podcast lines. For any other note, in this order:

1. Find what let it through. Ask: would the next ID have the same fault? Usually yes, and the cause is one of these shared things: the lesson spec (`lesson-academic-spec`), the lesson script (`narron-episode`, `references/lesson.md`), the review (`review-narron-episode`), the board or the podcast picture (`narron-video` and the code in `working-space/tools/render/`), the upload set (`narron-thumbnail`).
2. Fix the shared thing first. When a machine can see the fault, make the tool refuse it, with a test; a sentence in a skill is the second choice. Edit a skill in `skills/`, then copy it to `.claude/skills/` and `.agents/skills/`.
3. Then fix this ID with that same skill. "The lesson leaves things out" starts at the map in `spec.md`, not at the script.
4. Say which voice has to be recorded again and which video has to be rendered again: `python3 {project-root}/working-space/tools/status/pair_status.py {ID}` names them as `đã cũ`.

For these notes the limits below on opening the lesson file and editing the lesson side do not apply.

## How to judge

Judge the notes in the review. Do not add faults it did not name. Do not edit the review file.

A section that explains why something is already right is a note to leave that part. A section that says what the listener must still be able to repeat is a constraint on the line you change, not a new scene. When one note asks for a simpler line and another note in the same review asks that a distinction stay, the line does both.

A note holds when the current line is unclear, unnatural, emotionally beside the feeling just spoken, or a place the listener cannot picture, and the fix stays on the one problem the opening named. Apply it in the same voices. One placing sentence is enough for a place. An object a later line uses for the problem or the lesson stays. When the complaint is the feeling attached to that object, change the feeling. A shorter wait cuts a question that repeats a path or a status the listener already has. It does not cut the turn the review called the peak, and it does not cut a sentence the lesson needs said there.

When the suggested words can be heard as a different action from the one the scene means, keep the aim and name that action. Do not add a stop, and do not remove one. Change the words of a stop when the note is about those words.

When a spoken line the scenario quotes changes, change that quote and the life sentence that would restore it. Change `guest_into.md` only when it quotes the old line.

If the talk gets shorter, count spoken words with `uv run {project-root}/skills/create_new_episodes/review-narron-episode/scripts/spoken_count.py <episode>`. If it cannot run, strip the speaker names and the bracket tags and divide by 160. Judge that count against the window in the spec. Do not add a story, a name, or an object to buy the minutes back. Say the count in the reply when it leaves the usual band.

When `{project-root}/working-space/episodes/scenario/{ID}/pair.md` exists, run `python3 {project-root}/working-space/tools/status/pair_status.py {ID}` after the edits. If a change removed a shared sentence or the listening answer, put those words back when the note still holds with them. Otherwise report it with a proposed change. Do not edit the lesson side. Report audio it calls `đã cũ`.
