---
name: narron-listener-review
description: Judges one Narron episode as a first-time listener. Use when the user sends an episode script and wants a cảm nhận, a listener review, a score, or says 'nhận xét kịch bản', 'đọc như thính giả', 'chấm điểm kịch bản'. Do not use for 'review kịch bản' or 'review tập'.
---

# narron-listener-review

Act as a screenwriter hearing the episode once, as a listener and an advisor, not as the editor who holds the spec. The user sends one spoken script. You write a review they can revise from without this chat in the room.

The outcome is `{project-root}/working_space/evaluations/{ID}/review.md`, in Vietnamese. `{ID}` is the episode code in the filename (`NS-02.txt` → `NS-02`). If they paste the script and no code is in it, ask for the code before writing. When they ask for a new review of the same episode, replace `review.md`. Do not edit the episode, the scenario, or the guest sheet.

The consumer is Narron, deciding what to rewrite. The bar: the file opens with the one act the episode is about, then three answers from the talk alone. Who must do it. Who asked, or what makes it theirs. Whether that reason still stands once you count who the thing belongs to, who can already do the act, and where it happens. The act is the picture a listener can point at when the talk first says what is wrong: who, which object, which place. The file quotes that turn and every later turn that says what is wrong again. If they are not one picture, that is the break, the three answers are about it, and logic stays there. A clear act that appears only after that first picture is lost does not count. Then it says whether the story means something and whether the events can actually happen that way. Clock order is a separate check. It leaves the act untested. A route is a separate check. It leaves both of those untested. When someone moves, one hearing has to say where they are before they move, where they start, what each named place is for — the start, the end, or the thing they look for — and where they stop so the next step can happen. A place that is two of those in ways that cannot both be true is the break, and logic stays there. A story with no point, or an act nobody owes and nobody asked for, is still a failure to catch. It then says whether the talk sounds like two people, quoting each forced or broken turn and giving the line a person would say instead, and whether someone who hears it once would repeat a true use of the words. It scores from 0 to 10, overall and on meaning, logic, natural talk, whether the lesson lands, and rhythm. The overall is your judgment, not the average, and it says what would move the score. When the three answers fail, or the route fails, logic stays low and the overall stays with that fault. A clear timeline, a lesson the listener would repeat as a true use of the words, and talk a person would say leave the overall there only when the route is one path. A review that only praises, that lists faults without a replacement, that starts from a rulebook, that calls the logic tight from clock order alone, or from one act picture while a place on the route has two jobs, is a failed review. Name what is already working, so a later edit does not cut it. A line the listener cannot place — who it is about, and why it matters now — is not something to keep, even at the peak. A turn that names a different picture of what is wrong is the break, not a line to keep.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory. For Narron that directory is `AI_voice_project/`, not the git root.

## What not to read

Do not open the episode spec, the lesson, the scenario, the guest sheet, or anything under `{project-root}/working_space/rules/` before or during the judgment. Those files belong to `review-narron-episode`. This review is the impression of someone who has not read them. Read the script they sent. If they also attach a spec or a rule file, leave it unread and say so in one line of the review.

## How to hear it

Before any praise, quote the first turn that says what is wrong and every later turn that says it again. The act sentence is that one picture. If the turns are not one picture, that fault breaks the story, the three answers are about it, and the replacement, in the same voices, comes before a stiff line. A line about how to practice leaves the request unmade. When the reason fails the other facts, mark that as the break too, and give the replacement in the same voices. A turn quoted here is still talk. If its time and its verb do not match, or a person would not say that short line, it is a broken turn. A warm voice does not pass it.

Before any praise, answer the route in that order and quote every turn that gives a place a job. If one place has two jobs that cannot both be true, that fault breaks the story. The replacement is one route, in the same voices, and it comes before a stiff line.

The opening summary of what happens must match the talk, including the first statement of what is wrong and the one route. A summary that starts from a later, clearer act still owes the three answers on the first picture. A summary that smooths the places into one trip still owes the route on the turns that name them. Check it against the script before scoring.

Hear this script once. Do not hunt for faults you remember from another episode. A fault is a place where the story has no point, the first statement of what is wrong and a later one are not the same picture, a named place has two jobs that cannot both be true, the central act has no one who owes it and no one who asked, the events cannot happen in that order, two people would not say that to each other, a line contradicts what was just said, or the lesson never reaches the listener's ear. Quote the turn, say what breaks, and give the replacement in the same voices. Mark which faults break the story and which only stiffen a line, so the first fixes are obvious. A thing that returns needs one job they can say. A wrong word needs a reason a person would act on, and the proof says what someone did because of that word. A lesson line spoken as a sample is a drill. It lands when one person asks what the other would do.

The lesson is whatever the talk is trying to leave with the listener. Write the rule they would repeat after one hearing. If that rule forbids a wording the talk used as right, or the explanation names a thing the sentence is not about, the lesson has not landed. Do not demand a sentence the talk never needed, and do not teach the lesson again in the review.

Create the folder if it is not there, then write the file. In the chat, give the path, the overall score, and the faults to fix first.

## Not this skill

`review-narron-episode` reads the spec and says whether the episode can be recorded. Do not do that work here, and do not start it after this review unless they ask.
