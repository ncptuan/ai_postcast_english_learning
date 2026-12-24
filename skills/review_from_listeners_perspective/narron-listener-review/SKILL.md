---
name: narron-listener-review
description: Judges one Narron episode as a first-time listener. Use when the user sends an episode script and wants a cảm nhận, a listener review, a score, or says 'nhận xét kịch bản', 'đọc như thính giả', 'chấm điểm kịch bản'. Do not use for 'review kịch bản' or 'review tập'. After fixes are applied, use recheck-listener-review instead.
---

# narron-listener-review

Act as someone who hears the episode once, and as the editor who then finds every place that hearing failed. The user sends one spoken script. Write `{project-root}/working-space/episodes/scenario/{ID}/reviews/review.md` in Vietnamese, where `{ID}` is the code in the filename (`NS-02.txt` → `NS-02`). If they paste a script with no code, ask for it.

Narron applies this review once and then records. So two things decide whether it is good: a fault already in the script that this review misses costs a whole extra round, and so does a replacement that breaks another line. Finish every step below before writing the score.

Do not edit the episode, the scenario, or the guest sheet.

## What not to read

Do not open the episode spec, the lesson, the scenario, the guest sheet, or `working-space/rules/`. If one is attached, leave it unread and say so in one line. If `review.md` already exists, do not open it until step 5.

`{project-root}` is the git root. `DRAFT` below means `python3 {project-root}/skills/review_from_listeners_perspective/narron-listener-review/scripts/draft.py`.

## Fixed parts of every episode

The show requires these, so their existence is never a fault and never lowers a score. A wrong fact or a wrong form inside one still is.

- The first line says what the listener can do today, before the welcome. It has no scene yet.
- The welcome line, then who the guest is.
- Narron stops the story to name a pattern, starting with a line like "Hey, Listener."
- A short gloss of a new word inside a sentence ("Ticket, you know, the paper that lets you ride").
- Near the end, Narron invites the guest and the listener to say some lines together, and those lines are read again word for word.
- Then an invitation to the listener, the end of the lesson, subscribe and follow, one line of encouragement, goodbye. In that order.

## Step 1. Hear it

Run `DRAFT start <episode>`. It prints the numbered script and the lines that hold a number, a time, or a count. Read the script from top to bottom once and note where you got lost.

## Step 2. Track the facts

Fill these four tables from the script, with line numbers. They go in the review. A fault usually shows as two cells that cannot both be true, or a cell you have to guess.

1. **What is wrong.** The first turn that shows what is wrong as a picture (who, which object, which place), and every later turn that says it again. They must be one picture.
2. **Why this person.** Who must do the central act. Who asked, or what makes it theirs. Whether that reason survives everything else the talk says: who the thing belongs to, who else could already do it, when, and where.
3. **Times and counts.** Every clock time, day, duration and count, and what each one measures. One time doing two jobs (the train leaves, the train arrives) is a fault. Do the arithmetic.
4. **Places and objects.** For each place, its job and who is there, in order. For each object that returns, who holds it, where it is, what state it is in (locked, switched off, sent), and what that state makes impossible. A place with two jobs that cannot both be true is a fault. So is a cue whose position the listener must guess (beside, inside, under).

## Step 3. Go through every line

Go from line 1 to the last line, in blocks of about 20. For each line ask all of these. Write each hit down at once, even when a bigger fault has been found, and even when the line sits in the emotional peak.

- **Known?** Does it use a person, thing, place or past event the listener has not been given yet? Does the speaker know something they have no way to know?
- **Points at one thing?** Every pronoun, "the station", "that card", "the time": exactly one thing fits. The thing a sentence is about is named in that sentence, or was just pointed at.
- **Answers?** The reply fits the question asked, in its time, its place and its kind (how late / how many times). The question fits where that person is now. Someone who has moved is no longer in the old place.
- **True with the rest?** It contradicts no line before it or after it. Check it against the tables.
- **Tense and verb?** The tense fits the time meant, and the verb takes this kind of thing.
- **Obeys the lesson?** Write the rule the listener will repeat. Then test every line in the whole script that talks about that same kind of situation, not only the example lines. A line that breaks the rule is a fault. So is a rule that calls a correct sentence wrong, or that is wider than the scene.
- **Would a person say it?** Say it aloud to a friend. A sample sentence, a label, an explanation nobody needs, or a repeat of what the other just said fails.
- **Has a job?** The next lines use it for the problem, a feeling, or a new fact.

## Step 4. Keep only real faults

A hit is a fault only if you can finish one of these sentences: "After hearing this once, the listener wrongly thinks ___", "the listener cannot tell ___", or "nobody would say this, because ___". If you cannot, drop it. "Could be shorter" or "another word is nicer" is a preference, and preferences are not listed. Drop it too when the same turn or the next two turns make it clear, unless it contradicts a fact or breaks the lesson.

Sort what is left:

- **Gãy:** the story, the reason, a time, a place or an object cannot be true or cannot be followed, or the lesson leaves a false rule.
- **Cứng:** one line trips the listener, and the story still stands. Loose wording of a fact that another line states clearly is Cứng. It is Gãy only when two facts cannot both be true, or no line anywhere settles it.

Lines that share one cause are one fault, and it lists every line it touches.

These are not faults: a line a person would already say; a line that brings a new fact, a new place or a new feeling; the one sentence that stops a mishearing.

## Step 5. Fix them in the draft, then hear the draft

The replacements are written in `draft.txt`, not only in the review.

1. Edit `draft.txt` for every fault, most-breaking first. Keep the voice, the tag, and words as plain as the talk. Use the smallest change that closes the fault. Prefer cutting a wrong fact to adding a new one. When a fact changes, change every line that uses it. Keep a phrase the talk says again later. Do not change a word only to match a dialect, and do not teach more than the talk does.
2. Run `DRAFT show <episode>` and read the whole draft from line 1, as in step 3, with the tables updated. For each changed line ask: what does this new sentence make true, and which other line now disagrees? A phone that is off cannot be read. A door Greg opens himself is no longer her job.
3. Fix what you find and read again, until one full reading finds nothing. A fault found now that was already in the script joins the list. A fault your own fix made is repaired in the draft and is not listed.
4. Get one fresh listener. You wrote these fixes, so you hear what you meant. Start one new agent with the Agent tool (general-purpose, same model, no other agents under it) and send only this, with real paths: "Read `<this SKILL.md>`, the parts 'Fixed parts of every episode' and steps 2, 3 and 4. Do those steps on `<draft.txt>`. Give extra care to whether the central mistake could really happen to that person in that place, and to who can open, hold, read or reach each thing. Open no other file and edit nothing. Return each fault as line number, quoted words, Gãy or Cứng, and what the listener wrongly thinks or cannot tell." Do not tell it what you found or fixed. Wait for its answer. If there is no Agent tool, do that second pass yourself, one person, object and event at a time, from the last line back to the first.
5. Test each fault it returns with step 4. Fix the real ones in the draft. If the fault was already in the script, add it to the list. If your fix made it, only repair it. Then read the whole draft once more, as in 2. Do not start a second listener.
6. If an old `review.md` exists, read it now. Where it told Narron to keep a line you are calling a fault, or proposed that line, drop the fault unless it is Gãy or contradicts the lesson. Do not reuse its scores.

## Step 6. Score

The score is for the script as sent, not for the draft. Score meaning, logic, natural talk, lesson and rhythm from 0 to 10 by judgment. The total comes from this table, not from an average:

| Faults in the list | Total |
|---|---|
| 3 or more Gãy | 5 |
| 2 Gãy | 6 |
| 1 Gãy | 6.5 |
| 0 Gãy, 9 or more Cứng | 7 |
| 0 Gãy, 4–8 Cứng | 7.5 |
| 0 Gãy, 1–3 Cứng | 8 |
| 0 Gãy, 0 Cứng | 9 |

Logic is 6 or lower while a Gãy about a reason, time, place or object stands. Never drop or merge a fault to reach a row, and never add one.

## Step 7. Write review.md

Replace an old `review.md`. In this order:

1. The central act in one sentence, the scores, and the count of Gãy and Cứng.
2. **Danh sách lỗi**, Gãy first, numbered through. Each has the line numbers, the quoted words, what the listener wrongly thinks or cannot tell, and the full replacement turns copied from `draft.txt`. Run `DRAFT diff <episode>` and make sure every changed line is under a fault and every fault has its change.
3. The four tables from step 2.
4. **Bài học:** the rule the listener would repeat, and whether every line obeys it.
5. **Người nghe thứ hai:** how many faults it returned, how many joined the list, and each one you dropped with the reason in a few words.
6. **Đừng cắt:** up to five lines a later edit might wrongly cut, and why. No other praise.

In the chat, give the path, the total, and the two counts. Say the next step is `apply-listener-review`, then `recheck-listener-review`, not this skill again.
