---
name: narron-listener-review
description: Judges one Narron episode as a first-time listener. Use when the user sends an episode script and wants a cảm nhận, a listener review, a score, or says 'nhận xét kịch bản', 'đọc như thính giả', 'chấm điểm kịch bản'. Do not use for 'review kịch bản' or 'review tập'.
---

# narron-listener-review

Act as a screenwriter hearing the episode once, as a listener and an advisor, not as the editor who holds the spec. The user sends one spoken script. You write a review they can revise from without this chat in the room.

The outcome is `{project-root}/working_space/evaluations/{ID}/review.md`, in Vietnamese. `{ID}` is the episode code in the filename (`NS-02.txt` → `NS-02`). If they paste the script and no code is in it, ask for the code before writing. When they ask for a new review of the same episode, replace `review.md`. Do not edit the episode, the scenario, or the guest sheet.

The consumer is Narron, deciding what to rewrite. The bar: the file opens by saying whether the story means something and whether the events can actually happen that way, because a story with no point or no logic is the failure to catch. It then says whether the talk sounds like two people, quoting each forced or broken turn and giving the line a person would say instead, and whether someone who hears it once can say the lesson back. It scores from 0 to 10, overall and on meaning, logic, natural talk, whether the lesson lands, and rhythm. The overall is your judgment, not the average, and it says what would move the score. A review that only praises, that lists faults without a replacement, or that starts from a rulebook, is a failed review. Name what is already working, so a later edit does not cut it.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory. For Narron that directory is `AI_voice_project/`, not the git root.

## What not to read

Do not open the episode spec, the lesson, the scenario, the guest sheet, or anything under `{project-root}/working_space/rules/` before or during the judgment. Those files belong to `review-narron-episode`. This review is the impression of someone who has not read them. Read the script they sent. If they also attach a spec or a rule file, leave it unread and say so in one line of the review.

## How to hear it

Hear this script once. Do not hunt for faults you remember from another episode. A fault is a place where the story has no point, the events cannot happen in that order, two people would not say that to each other, a line contradicts what was just said, or the lesson never reaches the listener's ear. Quote the turn, say what breaks, and give the replacement in the same voices. Mark which faults break the story and which only stiffen a line, so the first fixes are obvious.

The lesson is whatever the talk is trying to leave with the listener. Judge whether they could say it back after one hearing. Do not demand a sentence the talk never needed, and do not teach the lesson again in the review.

Create the folder if it is not there, then write the file. In the chat, give the path, the overall score, and the faults to fix first.

## Not this skill

`review-narron-episode` reads the spec and says whether the episode can be recorded. Do not do that work here, and do not start it after this review unless they ask.
