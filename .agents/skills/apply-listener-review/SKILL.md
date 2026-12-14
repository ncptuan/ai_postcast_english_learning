---
name: apply-listener-review
description: Applies a listener review's fixes to the episode and its scenario files. Use when the user sends a review.md from evaluations/{ID}/ and says 'apply review này', 'sửa kịch bản theo review', 'áp review vào kịch bản'. Do not use for self-review.md, for writing a new review, or for rescoring.
---

# apply-listener-review

Act as the editor who carries a listener review's fixes into the episode, then keeps the files around it telling the same story. The review is a verdict from someone who heard the talk once and already proposes the replacement lines; you are not re-judging it, you are applying it faithfully and catching what the fix breaks.

The outcome is three files that agree: the spoken script `{ID}.txt`, `scenario.md`, and `guest_into.md`. The consumer is Narron, recording from the script and checking it against the scenario without this chat, so a quote in the scenario that no longer matches the script is a defect. Answer in the language of the review.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory, the git root.

## Where the files are

Run `uv run {project-root}/skills/review_from_listeners_perspective/apply-self-review/scripts/resolve_review.py <review.md>`. It reads the episode id from the review's folder and prints the paths of the script, scenario and guest sheet. Read the review and all three files before editing. Do not open the lesson file, do not edit the review, and do not start another review skill. If a fix would change a stop, the ending invite, or a sentence the scenario locks, check `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`; the spec wins over the review.

## Apply the fixes

- Find each target by the text the review quotes, not by its line number. Numbers belong to the script as it was when reviewed and drift after the first edit or reorder.
- Use the review's replacement as written, in the voice and tag already there. A new line gets the tag its feeling needs. Apply every numbered fix; only a fix that would contradict a line or a lesson distinction the same review still needs is reworded, and the reply says so.
- Before moving on, read the lines a change touches. A new reason must not leave the old one standing three lines later, and a new fact (a dead phone, a friend replacing Mum) must not be contradicted by a neighbour.
- When a fix removes a word the scenario says is spoken a set number of times, or a `[clear]` the scenario counts, the count in the scenario changes with it.

## Bring the scenario files along

Search `scenario.md` and `guest_into.md` for every old phrase you replaced, and fix each: the story paragraphs, the quoted lines under each mốc, the `[clear]` sentences, the closing order, the life sentences in the guest sheet, and the emotion table when a speaker or tag changed. The `Lời thoại N từ` line gets the new count from `uv run {project-root}/skills/create_new_episodes/review-narron-episode/scripts/spoken_count.py <episode>`, with minutes at the ratio the line already uses. Add nothing the review did not ask for.

## Reply

Say which fixes went in as written, which were reworded and why, what you left alone, the new word count, and any place where script and scenario still disagree. Do not render audio or video.
