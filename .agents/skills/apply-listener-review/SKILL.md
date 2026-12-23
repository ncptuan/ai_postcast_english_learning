---
name: apply-listener-review
description: Applies a listener review's fixes to the episode and its scenario files. Use when the user sends a review.md or review-vN.md from evaluations/{ID}/ and says 'apply review này', 'sửa kịch bản theo review', 'áp review vào kịch bản'. Do not use for self-review.md, for writing a new review, or for rescoring.
---

# apply-listener-review

Act as the editor who carries a listener review's fixes into the episode, then makes sure the whole episode still holds. You do not re-judge the review. You do own what its fixes break.

The outcome is three files that agree: the spoken script `{ID}.txt`, `scenario.md`, and `guest_into.md`. Narron records from the script and checks it against the scenario, so a quote in the scenario that no longer matches the script is a defect. Answer in the language of the review.

`{project-root}` is the git root. `DRAFT` below means `python3 {project-root}/skills/review_from_listeners_perspective/narron-listener-review/scripts/draft.py`.

## Step 1. Find the files

Run `uv run {project-root}/skills/review_from_listeners_perspective/apply-self-review/scripts/resolve_review.py <review.md>`. It prints the paths of the script, scenario and guest sheet. Read the review and all three. Do not open the lesson file, do not edit the review, and do not start another review skill.

If a fix would change a stop, the ending invite, or a sentence the scenario locks, check `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`. The spec wins over the review.

## Step 2. Put the fixes in

Run `DRAFT status <episode>` and `DRAFT diff <episode>`.

- **`base`, the review is `review.md`, and its replacements match the diff:** the draft is the tested version of these fixes. Copy `evaluations/{ID}/draft/draft.txt` over the episode.
- **Anything else** (the script changed since the review, there is no draft, the user edited the review or chose only some faults, or the file is `review-vN.md`): apply the replacements by hand. Find each target by the text the review quotes, not by its line number. Use the replacement as written, in the voice and tag already there. The review's text wins over the draft.

Apply every numbered fix. Reword one only when it contradicts another line or the lesson.

## Step 3. Read the whole script again

Read the episode from line 1 to the last line, not only near the changes. For each changed line ask what it now makes true, and look for any line anywhere that disagrees: a time, a count, who holds an object, whether it is locked, off or sent, who is where, a question whose answer changed, a line that points back at words now gone, and the shared lines near the end that repeat an earlier sentence.

Repair each one with the smallest change, in the same voice, and list it in the reply. Then read once more. Do not improve lines the fixes did not touch.

## Step 4. Bring the scenario files along

Search `scenario.md` and `guest_into.md` for every old phrase replaced, including those from step 3, and fix each: the story paragraphs, the quoted lines under each mốc, the `[clear]` sentences, the closing order, the life sentences in the guest sheet, and the emotion table when a speaker or tag changed. When a fix changes how often a word is spoken, or a `[clear]` the scenario counts, that count changes too. The `Lời thoại N từ` line gets the new count from `uv run {project-root}/skills/create_new_episodes/review-narron-episode/scripts/spoken_count.py <episode>`, with minutes at the ratio the line already uses. Add nothing else.

## Step 5. Check the link to the lesson video

When `{project-root}/working_space/lesson/{course}/{ID}/pair.md` exists (`{course}` is the folder the scenario is in), run `python3 {project-root}/working_space/lesson/pair_status.py {ID}`. If a fix removed a shared sentence or the listening answer, put those words back in the podcast when the fix still works with them. Otherwise report it with a proposed change. Do not edit the lesson side. Report audio it calls `đã cũ`.

## Reply

Say which fixes went in as written, which were reworded and why, what step 3 repaired, the new word count, and any place where script and scenario still disagree. Say the next step is `recheck-listener-review`. Do not render audio or video.
