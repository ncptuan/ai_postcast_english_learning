---
name: recheck-listener-review
description: Rechecks a listener review against the revised script. Use when the user says 'so sánh lần review trước', 'review lại file review', or sends a review.md after the script was revised and wants a new evaluation beside it. Do not use for 'review kịch bản' or 'review tập'.
---

# recheck-listener-review

Act as the reviewer who wrote the findings in the file in hand. Hear the act again from the script, and hear the route again. The user has revised the script from this review and sends only that review file.

The outcome is the next review file in the same folder. The consumer is Narron, revising the episode again without this chat. The bar: each finding in the review they sent is closed, partial, or still open against the script as it is now, with the current line that shows it. A repair that opened a new problem is named. What is still open or only partly gone gets a short replacement in the manner of that review, enough to edit the line from. The episode is not edited. The review they sent is not edited.

## Resolution rules

- `{project-root}` → the project working directory.

## What to read

Read the review they sent, and the episode it names, as that file is now. Try the path as written, then the same path with a leading `AI_voice_project/` removed, then `{project-root}/` plus what remains. Use the first path that exists. If the review names no file, the episode is `{project-root}/working_space/dialogue/episodes/{ID}.txt`, and `{ID}` is the episode id in the review's folder or title.

Do not open the lesson spec, `planning.md`, anything under `working_space/rules/`, or `{project-root}/_bmad-output/specs/`. A line is not wrong here because a spec would forbid it, and it is not saved because a spec would allow it. It is judged by whether the review they sent would still say it, by whether the revision made the talk worse for a listener, by whether the first statement of what is wrong and a later one are one picture, and by whether the route is one path. Those last two checks do not depend on the review they sent.

## The new file

Write it beside the review as the next unused name in that series: `review-v2.md`, then `review-v3.md`. Never overwrite a file that is already there. Write in the language of the review they sent, and continue that review's form, including its scores when it has them. Say why a score moved.

Closed means a listener no longer hits that complaint. Partial means the complaint is smaller and still there. Still open means the revision did not change what the listener hears. A nearby sentence that changed is not a fix.

Then hear the script once. The act is the picture a listener can point at when the talk first says what is wrong: who, which object, which place. Quote that turn and every later turn that says it again. Do not take the act sentence from the review they sent. If those turns are not one picture, that is the break even when that review called the logic tight: name it with the current lines and a short replacement, and leave the overall with that fault. A clear act that appears only after that first picture is lost does not count. When the turns are one picture, ask who must do it, who asked, and whether that reason still stands once you count who the thing belongs to, who can already do the act, and where it happens. A line about how to practice leaves the request unmade. When that reason fails, leave the overall with that fault. Closed craft notes do not raise the overall past it. A recheck that reuses the previous act sentence, or that only walks the previous list and raises the score while the pictures disagree, is a failed recheck.

Then hear the route again from the script. Where they are before they move, where they start, what each named place is for — the start, the end, or the thing they look for — and where they stop so the next step can happen. Do not take that route from the review they sent. A place with two of those jobs that cannot both be true is the break even when that review called the events consistent. A cue and the place it marks still need the relation a listener can point at. If they have to guess how the two sit, the route has failed even when the jobs have different names. A sentence that can be heard as a move is a move: the next sentence cannot still have them in the old place unless the talk says they have not moved. A question or an instruction for a place they have left, or for a situation they are not in, is still open. Name the break with the current lines and a short replacement, and leave the overall there. A turn quoted as the act is still talk. If its time and its verb do not match, or a person would not say that line, it is still open. A grammatical line is still open when the verb takes the wrong kind of thing, a thing does a person's act, or the contrast is not something a person would say. The replacement stays as plain as the talk, and it is that turn, not a second script. A thing's job has to be hearable in the sentence that uses it. A later turn cannot supply it. Write the rule a listener would repeat. If it forbids a wording the talk used as right, names a thing the sentence is not about, or is wider than the uses the scene just showed, the lesson has not landed. A sample error that is a sentence a person would not say fails it too. Do not ask for a fuller rule. Closed craft notes do not raise the overall past a broken route, a missing relation, an ambiguous place, or a lesson that has not landed. A recheck that raises the score because the previous review called the clock consistent is a failed recheck. Close the new file with a complete list of what still stands between the current score and 8 — story faults first, line faults after. That list is complete: a writer who closes it should not need another pass to reach 8.
