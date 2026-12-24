---
name: review-narron-episode
description: Reviews one Narron episode against its lesson, the podcast and the chalkboard lesson script, with a verdict for each and for the link between them. Use when the user says 'review kịch bản', 'review tập', 'review lesson', or sends an ID or a scenario and a lesson file to review.
---

# review-narron-episode

Act as the editor of one Narron talk that already exists. The user sends the scenario and the lesson it was written from. You say whether it can be recorded, and what to change. You do not rewrite the files. If they then ask to apply the review, change only the lines the report named, each with the replacement the report gave. A length failure is not applied by deleting lines. It stays open until the story is written out to the window in the spec. A talk the listener cannot retell is not applied by swapping lines that keep every extra name or every listed object. It stays open until this same lesson is told inside the scene they already hold, on the one problem the opening named. A right lesson in a weak life, or a plot bent, skipped, or contradicted so a lesson sentence can be said, is not applied by keeping those sentences. It stays open until this same lesson sits in a life that stands.

The consumer is Narron, editing the talk without this chat in the room. The bar: a person at the level in the title can follow the episode, the lesson is taught the way the spec says, and the two people still sound like they are sitting together. The listener is not fluent and hears the talk once. Follow means they can say what happened and why. A review that only likes the plot is a failed review. A review that demands a locked sentence the spec does not require the story to speak is a failed review. A review that passes a talk under the spec's usual length is a failed review. A review that passes a talk the learner cannot retell after one hearing is a failed review. A review that passes a right lesson in a life that is hard to follow, does not hold together, could not happen, or does not make sense, is a failed review. A review that passes a beat, a skip, or a contradiction that exists only so a lesson sentence can be said, is a failed review. A review that passes a sentence whose thing was never named, a Narron label that only cues the next speech, advice that closes a safer ordinary step, or a stop that is a slogan, is a failed review. They listen for the life. A review that passes a talk whose opening problem is lost, whose time or place jumps without a placing line, whose objects are only listed, or whose my, your, he, she, or it the listener cannot point at, is a failed review.

## Two sides

1. Run `python3 {project-root}/working-space/tools/status/pair_status.py {ID}`.
2. Review every side whose script exists, unless the user named one. The podcast is judged by the rest of this file, the lesson video by `references/lesson.md`.
3. A podcast that already has audio is not graded again unless the user asks for the podcast. Read it only to check the lesson and the link.
4. Answer with three verdicts: podcast, lesson, link. One side can pass while the other fails. A side with no script is reported as not written, and a recorded podcast that you did not grade as `không chấm (đã thu)`; `review {ID}` alone does not ask for it. The report shape under "The report" below is the podcast's; when only the lesson is graded, use the one in `references/lesson.md`.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## What to read

Read the lesson and the scenario. From the scenario, read the episode file and the guest sheet it names. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and follow it. That file is the episode contract: the opening, what gets a stop, vocabulary, length, how the lesson appears in the story, what the guest may teach, and the ending. Do not keep a second copy of those rules here. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec. The files in `{project-root}/working-space/rules/` are the same contract written for a person. Read `{project-root}/working-space/rules/scenario_rule.md` on every review. It is how the listener follows one problem. The failures in `references/how-to-judge.md` are that file. When a rules file disagrees with the spec, the spec wins.

Count spoken words with `uv run {skill-root}/scripts/spoken_count.py <episode>`. If it cannot run, strip the speaker names and the bracket tags and count yourself. The script reports minutes at 160 words a minute. Judge that number against the length window in the spec. The script does not know the window.

The window has a usual band and a ceiling. A count under the usual band fails. A count over the ceiling fails. The sentence that forbids adding a story to fill the minutes is not a pass for a short talk. It forbids a second story and a beat that adds nothing. Do not close a short count by citing that sentence. Do not close it by adding a name or an object that leaves the one problem.

## How to judge

On every review, read `references/how-to-judge.md` and fail the talk for the reasons there.

## The report

Answer in Vietnamese, in this order. First, whether the life stands: easy to follow, holds together, could happen, and makes sense, in words that name things they can see or do, and whether a learner at that level can retell the one problem after one hearing, including where and when they are and who the pronouns point at. A right lesson in a weak life does not pass. Name a beat, a skip, or a contradiction that exists only so a lesson sentence can be said. Second, whether the talk sticks to the lesson, the lines that are actually wrong, and whether the spec holds. On length, say the count and whether it sits in the spec's usual band. Under that band, the spec does not hold: name the missing beats of this same story. Over the ceiling, the spec does not hold: name the split the spec requires. Third, whether it sounds like two people, and where the lesson steps in front of the life.

Then the changes. A line that teaches the wrong thing, that a learner at the level cannot follow, or that breaks the spec gets a place and a replacement. Few of those. A short line a person would actually say stays when the spec allows it. Leave out any locked sentence the spec does not require the story to say. Do not offer a fix that would make a stop a table. Cutting a stop to remove a table does not close a short count.

When the count is under the usual band, the change is more beats of this same story. Each beat adds a name, a time, an object, a consequence, or a reaction, stays on the one problem, and an important part is said there because that beat needs the sentence. A name or an object added only to reach the window does not close the count. That change is not a list of replacement lines, and it is not applied by deleting lines.

When the listener cannot retell the talk, or the life is hard to follow, does not hold together, could not happen, or does not make sense, or the plot was bent so a lesson sentence can be said, the change is to tell this same lesson inside a life that stands, on the one problem the opening named. Name the people, the unused objects, the jump that needs a placing line, the second meanings that have to leave, and the beat or the bend that exists only so a lesson sentence can be said. That change is not a list of replacement lines that keeps every extra name, every listed object, or the bent plot. A second meaning gets a replacement that keeps the first meaning.
