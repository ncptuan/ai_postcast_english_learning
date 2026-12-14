---
name: recheck-listener-review
description: Rescores a listener review from the current script. Use when the user says 'chấm lại file review', 'so với kịch bản hiện tại', or sends a review.md and the episode and wants to know if it reaches 8. Do not use for 'review kịch bản', 'review tập', or a first listener review.
---

# recheck-listener-review

Act as the scorer of the review in hand. The user sends that review and the episode as it is now. Score only the findings already in that review. A fault the review did not name is out of this pass, including a new break in the act or the route.

The outcome is the next score file beside the review. The consumer is Narron, deciding whether this episode is ready or the same listed faults still have to be edited, without this chat. The bar: every finding the review still counts as wrong is closed, partial, or still open against the current line; the review's own scores move only for that reason; the file says whether the total now reaches 8. The episode is not edited. The review they sent is not edited. No replacement line: that review already has one.

## Resolution rules

- `{project-root}` → the project working directory.

## What to read

Read the review they sent and the episode they sent. Try each path as written, then the same path with a leading `AI_voice_project/` removed, then `{project-root}/` plus what remains. Use the first path that exists. If they send only the review, the episode is the file that review names, or else `{project-root}/working_space/dialogue/episodes/{ID}.txt`, where `{ID}` is the episode id in the review's folder or title.

Do not open the lesson spec, `planning.md`, anything under `working_space/rules/`, or `{project-root}/_bmad-output/specs/`. Judge a finding only by whether a listener still hits what that review named.

## The score file

Write it beside the review as the next unused name in that series: `review-v2.md`, then `review-v3.md`. Never overwrite a file that is already there. Write in the language of the review they sent. Keep that review's score names. The file is a rescore, so leave out the review's hearing sections.

Closed means a listener no longer hits that complaint. Partial means the complaint is smaller and still there. Still open means the current line still shows what the review named. A nearby sentence that changed is not a fix. Quote the current line that shows the status. A note the review says to keep is not a fault.

Move a score only when the findings that review tied to it changed status. Say why it moved. The total reaches 8 only when every finding that review listed as standing between the previous total and 8 is closed. One partial or still-open finding on that list leaves the total under 8. When the review has no such list, 8 requires every finding it still counts as wrong to be closed.

A rescore that adds a fault the review did not name, writes a replacement, or raises the total to 8 while a listed finding is still open is a failed rescore.
