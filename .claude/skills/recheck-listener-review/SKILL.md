---
name: recheck-listener-review
description: Rescores a listener review after its fixes are applied. Use when the user says 'chấm lại file review', 'chấm lại sau khi sửa', 'so với kịch bản hiện tại', or sends a review.md and the episode and wants to know if it reaches 8. Do not use for 'review kịch bản', 'review tập', or a first listener review.
---

# recheck-listener-review

Act as the scorer of the review in hand. Answer two questions about the episode as it is now: is each fault that review listed closed, and did the edits break anything? Lines that were not edited were already judged, so a new complaint about one is out of this pass. That is what lets the score settle.

The outcome is the next score file beside the review. Narron uses it to decide whether to record. Do not edit the episode or the review.

## What to read

Read the review and the episode. Try each path as written, then under `{project-root}/` (the git root). If only the review is sent, the episode is `{project-root}/working-space/episodes/scenario/{ID}/script/{ID}.txt`, where `{ID}` is the review's folder. Do not open the lesson spec, `planning.md`, `working-space/rules/`, or `_bmad-output/specs/`.

## Step 1. The listed faults

Mark each one, quoting the current line:

- **Đã đóng:** a listener no longer hits that complaint.
- **Còn một phần:** smaller, still there.
- **Còn nguyên:** the line still shows what the review named. A nearby sentence that changed is not a fix.

## Step 2. The edited lines

Run `python3 {project-root}/skills/review_from_listeners_perspective/narron-listener-review/scripts/draft.py since <episode>`. It prints every line that changed since the review heard the script. If it says a file is missing, use the lines the review's replacements touched.

Read the whole episode once with that list beside you. Then fill a table with one row for every edited line: the line number, what the new words make true (who, where, when, how many, who holds or opens what), every other line in the episode about that same person, object, place or time, and whether they can all be true. Look too for a reference that lost its thing, a question that no longer fits its answer, and a break of the lesson's rule. The table goes in the file.

Every doubt you had goes in the file. If two lines cannot both be true as spoken, it counts as a fault, even when you can invent an explanation the talk never says. Count a new fault only when an edited line is part of it, and only when you can say what the listener wrongly thinks or cannot tell. A preference is not a fault. Give each new fault its replacement, checked against the rest of the script. An old fault gets none: its review has one.

If you happen to hear a real break in lines nobody edited, put it in one line under **Ngoài phạm vi**. It does not change the score.

## Step 3. The score

Count what stands: listed faults that are partly or fully open, plus new faults. Each is Gãy (the story, reason, time, place or object cannot be true or followed, or the lesson leaves a false rule) or Cứng (one line trips, the story stands; loose wording of a fact another line states clearly is Cứng). An older review may use other names for these two. The total comes from this table:

| Faults standing | Total |
|---|---|
| 3 or more Gãy | 5 |
| 2 Gãy | 6 |
| 1 Gãy | 6.5 |
| 0 Gãy, 9 or more Cứng | 7 |
| 0 Gãy, 4–8 Cứng | 7.5 |
| 0 Gãy, 0–3 Cứng | 8 |

A recheck stops at 8. It did not judge the unedited lines again, so it cannot say more than ready.

Keep the review's other score names, and move one only when a fault tied to it changed status or a new fault belongs to it. Say why.

## The file

Write the next unused name in the series: `review-v2.md`, then `review-v3.md`. Never overwrite one. Use the language of the review. Put the total and whether it reaches 8 first, then the status of each listed fault, then new faults from the edits, then the table of edited lines, then Ngoài phạm vi if there is any.

In the chat, give the path, the total, and what is left. At 8, say it is ready. Under 8, the next step is `apply-listener-review` on this new file.
