# Writing the lesson side

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. Read it first. If this file and that spec disagree, the spec wins. The finished example is A2-03: `working-space/episodes/scenario/A2-03/spec.md`, `pair.md` and `lesson.md`. Copy their shape, not their sentences. Lessons before A2-03 are shorter and narrower than this contract now asks: do not copy their size.

Paths below are under `{project-root}/working-space/`.

## 1. Pair file: `episodes/scenario/{ID}/pair.md`

Write it before either script. It has these headings, as in the A1-05 file:

- `## Ý chính`: one or two sentences, the Trục of the lesson file.
- `## Câu chung`: 1 to 3 numbered sentences, each `1. Sentence.`. Both scripts say each one word for word. Prefer a sentence that the lesson file locks and the podcast also says unchanged. If the podcast has none, take a podcast sentence that follows the lesson file's rules, and note in the tracking file that it comes from the story.
- `## Phần riêng`: what only the lesson teaches (the map rows without `có`), what only the podcast has.
- `## Việc giao nghe`: what the viewer listens for in the podcast.
- One line `**Đáp án, không đưa vào lesson:**` followed by the whole podcast sentence in backticks, with only the words the viewer has to find inside double quotes (the lesson may not say those words together): `` `"The hotel is in the left."` ``. Without the double quotes the check fails.
- `## Tiêu đề`: a table with both titles, written now, together. Lesson: opens with the grammar words a learner types for the whole point, not only for the podcast's slice, ends `Narron English Lesson`. New podcast: opens with the story, then what it teaches, ends `Narron English Podcast`, and names the accent the listener hears with the word accent (Giọng thu in `guest_into.md` when that row exists, otherwise Accent). Fill the podcast title after the guest is written. A podcast that already has `upload.md` keeps its title; if that title contradicts `guest_into.md` (for example the accent), copy it unchanged and tell Narron. Three parts split by ` | ` (`\|` inside the table), 100 characters or fewer, no level, no episode number.
- `## Link YouTube`: a table, `chưa có` for both.

When one side already exists, fill the pair file from it and write only the other:

- Podcast exists: take the shared sentences out of its txt word for word, and choose one listening task yourself: something said aloud there that uses what the lesson teaches, preferably from the middle of the story.
- Lesson exists but no podcast: keep `pair.md` as it is. The new story must say every shared sentence and contain the detail the lesson sends the viewer to hear.

Order in one run: pair file, podcast, lesson, link check.

## 2. Lesson script

Write `episodes/scenario/{ID}/lesson.md`: a table `| # | Lời giảng | Bảng |`, numbered from 1 through the whole file, in the parts below. The Bảng cell says what the board does: viết, vẽ, gạch, lau, để trống.

Then write `episodes/scenario/{ID}/script/{ID}-lesson.txt` from the Lời column: one `Teacher: [tag] words` line per row, same words, same order, with delivery tags as in `A2-03-lesson.txt`. A `[pause 3]` line goes right after each question and before its answer.

**The lesson teaches the point, not the podcast.** Someone who never hears the podcast must be able to use the point in their own life after this video. "The podcast does not have it" is never a reason to leave something out.

Grammar lesson (A1 to C2), in this order:

1. Print the map: `python3 working-space/tools/status/pair_status.py map {ID}`. No map means the lesson file is an older one: stop and say that `lesson-academic-spec` has to add it first (its section "An older spec").
2. Write the parts below. Part 3 goes through **every** row of the map, in the order of the table.

   | Part | Time | Content |
   | --- | --- | --- |
   | 1. Problem | 10–20 s | one thing the learner wants to say and cannot, no long greeting |
   | 2. Big idea | 15–25 s | one sentence, one picture |
   | 3. The map | 180–300 s | dạng, cách tạo, dùng khi, dấu hiệu, không dùng khi and lỗi hay gặp |
   | 4. Your turn | 40–80 s | three to five questions, `[pause 3]` after each |
   | 5. To the podcast | 15–25 s | the idea again, one thing to listen for |

3. Open each section of part 3 with one short line that says where we are: "First, how do we make it?" "Now, when do we use it?" "Which words go with it?"
4. Inside a section: example first, rule second. One row of the map gets two to four short turns. Say every string of its `Phải nói` cell exactly as written there.
5. Take the examples from `## Câu cho lesson`, from different situations. At most a quarter of the turns may use the podcast's own words, and that quarter already holds the shared sentences and part 5.
6. Part 4 asks about different sections: one about the form, one about how it is made, one about when to use it or which word goes with it. At least one question is outside the podcast's theme.
   - The answer turn is: the answer, one short reason when it helps, then the whole right sentence. That sentence is the last one of the turn: `For. It tells how long. I've worked here for five years.`
   - In at least half of the questions that last sentence is new: the lesson has not said it before. A question whose answer was heard word for word tests memory, not the point. Take a sentence of `## Câu cho lesson` that part 3 left out, or change the person, the verb or the place of one it used. A machine compares the sentences of each answer turn with everything said before.
7. Part 5 shows one whole model sentence again, not only loose words.
8. Count: 550 to 950 spoken words. Under 550 means a row was skipped or only named. Over 950 means a row was told twice.

Rules for every lesson:

1. One speaker only, `Teacher:`. Narron is the podcast's host and is not in the lesson. Easy English: one idea in a sentence, words of this level. The label is not spoken, and the lesson never says `I'm Narron`: another voice reads it. Open with the point: `Today we'll learn the past simple, part by part.` A1-01 was posted with it; do not copy that.
2. Forms and rules come only from the lesson file. Its wrong-use section supplies the "be careful" parts.
3. The explanation matches the picture. If the point is the table, do not point at the chair.
4. The board writes only words Teacher says. Three things may stand there unspoken: numbering, the heads of columns (V1 V2 V3), and the podcast card. The recap is the one place old words come back.
5. Verb forms and signal words go on the board as columns, so the viewer can stop the video and copy them. The yes sentence, the no sentence, the question and the short answer stand there together once, and stay until the talk leaves the form.
6. The last row's Bảng cell is always `Thẻ podcast {ID}`. Teacher does not have to say the ID; the board has to show it.
7. Do not tell how the podcast ends. Do not say the answer words.
8. A wrong sentence is called wrong where it appears, in the opening too: `Don't say, she have.` before it, or a strike on the board before the next line. A viewer who looks up for one second must not learn it as right.
9. A person of the podcast is introduced before the name is used alone: `In our podcast, a new student, Aino, is looking for her hotel.`
10. A rule is as wide as it is true. `Always comes before go` is too narrow; `Always comes before the main verb` is right. `Add S` is too wide; `In a yes sentence, with he, she, or it, add S` is right. When a rule has a limit the lesson does not teach, say `most` or `usually`.
11. The first turn is one thing the learner sees or wants, told in plain words. It does not open with a broken sentence to repair: a beginner does not know yet that it is broken.
12. A small word that is the thing being taught does not open a sentence on its own, and does not end one. The ear hears `But shows a different idea` and `Do goes with I` as broken talk, because it cannot see the chalk. Say `The word but shows a different idea.` `Say do with I and you.` `We don't use the word the with them.`

NS lesson (a way of practising, not grammar; 400 to 650 spoken words, no map). The viewer has to be able to do it alone tomorrow. In this order:

   | Part | Content |
   | --- | --- |
   | 1. The mistake | where learners go wrong when they practise, in one picture they recognise |
   | 2. The method | two or three steps, as a list on the board. The list stays until the whole list has been said. Then each step: what to do, with what, how long |
   | 3. The model | Teacher does it with one short sentence |
   | 4. You do it | at least two turns with `[pause …]`, done **the way that NS lesson file describes**. Every step that can be tried inside a video is tried once |
   | 5. Tomorrow | what to take (which clip, how long), the steps, how many times, and what to look at to know it worked. A list on the board. The word `tomorrow` is said |
   | 6. To the podcast | the steps again and one whole sentence that is the rule of the method (`First you understand, then you copy.`), then one thing to listen for |

- Everything the source does not print and the viewer still needs (what to take, how many times, how to know it worked) comes from the section `## Lời hướng dẫn của Narron cho lesson` of the lesson file. Say it as Narron's own advice, never as the writer's or the study's.
- A step has the name of what the viewer does alone tomorrow: `copy the voice`, not `say it after me`. When Narron makes a step easier than the source does, say so: `Here is an easy way.`
- Part 5 names one real place to take the audio from. Narron's podcast is one: its words stand on the screen, so the viewer looks away the first time.
- Part 6: when the podcast person has the trouble of part 1, say that trouble in one or two plain sentences, then the listening task. It is the best reason to go and listen.
- A method done after the speaker (repeat after a pause) puts the `[pause …]` after the model sentence. A method done at the same time as the speaker (shadowing) puts the `[pause …]` before it, to get ready, and the viewer speaks together with the next turn. That turn opens with a count, so both voices start together: `Now say it with me. Get ready.` `[pause 2]` `Three, two, one. Thank you for coming.` Without the count nobody knows when the voice starts. Say clearly which one, and in part 5 say to stop the audio when the method needs that.
- Explain a word the method needs before using it: `A clip is a short piece of audio.` `The script is the written words.` Words of the level of the file only.
- A number for tomorrow (a length, a count) comes from the lesson file. When the file has none, give a small one as a start, not as a rule: `Start with three times.`
- Telling about research, a review, or one learner's post: at most three turns in the whole lesson, and at most two numbers. A number the viewer will not use tomorrow stays in the podcast. The viewer came to do something, not to hear who measured what. When the lesson file is about results and locks no method (NS-05, NS-06), put the result in one plain idea, then take two small tasks from it that the viewer does in the video and again tomorrow.
- Keep the strength of claim the NS lesson file has; one learner's report is not a general rule. Coaching and linking lines are allowed, but add no claim the file does not support.
- An NS title opens with the practice words a learner types, such as "Shadowing English".

The figures the board can already draw are in `tools/render/chalk/page/figures.js`. Use those first. They are shared: a new one is added, an existing one is not changed. Name any new figure the script needs when you report.

### Redoing a lesson that exists

Only when the user asked for it. The podcast of the ID is finished and often already posted: not one word of it changes.

1. Read the newest review section in `docs/tracking/lesson-{ID}-tracking.md`, when there is one. Its map says what was missing, `Câu nên sửa` lists lines not to say again, `Cần chốt` lists what Narron decided.
2. `pair.md`: keep `## Câu chung`, the answer line, the podcast title and the links as they are. Change the listening task only when it asks for something the map makes the lesson teach; then choose another thing said aloud in the podcast txt. Bring `## Ý chính`, `## Phần riêng` and the lesson title up to the map.
3. Write the lesson again from the map, from line 1. Do not patch the old one: it was built for three points. Keep an old line when it is right and still has a place.
4. Old audio, word times and board belong to the old words. Do not repair them here.

## 3. Check against the lesson file, item by item

Write `docs/tracking/lesson-{ID}-tracking.md` (model: `docs/tracking/lesson-A1-05-tracking.md`). Go through the lesson file one item at a time, not from memory, and fill three tables:

- the map: each row's code, the turns that teach it, and whether a learner who heard only those turns could use it. "Named but not explained" is not taught;
- missing or wrong: what the file says, what the script lacked, the fix;
- left out on purpose: the item and why. A row of the map is never on this list.

Also record the files read, the steps taken, the word count, what was not checked, and a `## Bài học cho workflow` table. Fix the script and `txt`, then check again.

## 4. Gate

Run `python3 working-space/tools/status/pair_status.py {ID}`. Run it whichever side you wrote. Continue only when it says `liên kết đạt`; with only one script written it cannot check the link, so say that. Each problem it lists is fixed in the side you wrote in this run. A problem in a side that already existed goes to Narron with a proposed fix; do not edit that side. Then stop for Narron to approve the script.
