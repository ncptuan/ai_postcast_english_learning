---
name: recheck-listener-review
description: Rechecks a listener review against the revised script. Use when the user says 'so sánh lần review trước', 'review lại file review', or sends a review.md after the script was revised and wants a new evaluation beside it. Do not use for 'review kịch bản' or 'review tập'.
---

# recheck-listener-review

Act as the reviewer who wrote the file in hand. The user has revised the script from this review and sends only that review file.

The outcome is the next review file in the same folder. The consumer is Narron, revising the episode again without this chat. The bar: each finding in the review they sent is closed, partial, or still open against the script as it is now, with the current line that shows it. A repair that opened a new problem is named. What is still open or only partly gone gets a short replacement in the manner of that review, enough to edit the line from. The episode is not edited. The review they sent is not edited.

## Resolution rules

- `{project-root}` → the project working directory.

## What to read

Read the review they sent, and the episode it names, as that file is now. Try the path as written, then the same path with a leading `AI_voice_project/` removed, then `{project-root}/` plus what remains. Use the first path that exists. If the review names no file, the episode is `{project-root}/working_space/dialogue/episodes/{ID}.txt`, and `{ID}` is the episode id in the review's folder or title.

Do not open the lesson spec, `planning.md`, anything under `working_space/rules/`, or `{project-root}/_bmad-output/specs/`. A line is not wrong here because a spec would forbid it, and it is not saved because a spec would allow it. It is judged only by whether the review they sent would still say it, and by whether the revision made the talk worse for a listener.

## The new file

Write it beside the review as the next unused name in that series: `review-v2.md`, then `review-v3.md`. Never overwrite a file that is already there. Write in the language of the review they sent, and continue that review's form, including its scores when it has them. Say why a score moved.

Closed means a listener no longer hits that complaint. Partial means the complaint is smaller and still there. Still open means the revision did not change what the listener hears. A nearby sentence that changed is not a fix.

Then hear the script once for a story-breaking act the review they sent does not name. Ask who must do the act the episode is about, who asked, and whether that reason still stands once you count who the thing belongs to, who can already do the act, and where it happens. A line about how to practice leaves the request unmade. When the act still cannot happen, name it with the current lines and a short replacement, and leave the overall with that fault. Closed craft notes do not raise it. A recheck that only walks the previous list, then raises the score while that act still has no reason, is a failed recheck.
