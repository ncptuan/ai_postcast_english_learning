# Reviewing the lesson side

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. The story tests in this skill (life, two people, stops) do not apply to the lesson. It is a lecture.

Read `episodes/scenario/{ID}/pair.md`, `lesson.md`, `episodes/scenario/{ID}/script/{ID}-lesson.txt`, the lesson file, and the podcast txt. Paths are under `{project-root}/working-space/`.

## Checks, in order

1. Run `python3 working-space/tools/status/pair_status.py {ID}`. Report every problem it lists: table and txt differ, word count, pauses, a row of the map not said, too many of the podcast's own words, a shared sentence missing, the answer said aloud. Do not count these by hand.
2. **Is it the whole point?** An incomplete lesson is `chưa đạt`, whatever else is good. When the lesson file has `## Bản đồ bài giảng`:
   - Answer these six questions using only the script, as a learner of this level: what does it look like, how do I make it, when do I use it, which words go with it, when do I not use it and what do I say then, what do learners get wrong. Quote the turn that answers each. A question with no turn, or with a turn that only names the thing, fails.
   - Look at the map itself. Would a teacher of this level expect a use, a form, or a signal word that is not there and that no other row of `planning.md` owns? Report it as a gap of the lesson file.
   - Say one sentence about your own day with the point, from a situation the script did not use. If the script does not give you enough to build it, name what is missing.
   - Read the examples in a row. When most of them are about the podcast's story or theme, or use one verb, fail the lesson and name the turns to change.
   An older lesson file has no map: say so in one line and go on. An NS lesson has none; item 8 is its test.
3. Go through the lesson file item by item. Each rule and form in the script is in that file. An example is in the file, or it is a printed pattern with a word of this level. List items the script should teach and does not.
4. No sentence that is easy but wrong. No rule that forbids something the lesson file allows, and none that is wider or narrower than the truth (`Always comes before go`). A wrong sentence is called wrong where it appears, in the opening too. A person of the podcast is introduced before the name stands alone. Read the script with your eyes shut to the board: a small word that is being taught (`but`, `do`, `in`) does not open a sentence without `the word` before it.
5. With the sound off, the Bảng column alone still gives the main idea.
6. Each picture matches its explanation.
7. The board writes only words Teacher says, outside the recap, numbering, the heads of columns, and the podcast card. The last row of the Bảng column is the podcast card with the ID.
8. Grammar lesson: a learner at that level can answer the questions of "Your turn" from this video alone, and they ask about different parts of the map. Answer each one yourself using only what the script taught. At least half need the viewer to use the point in a sentence the lesson has not said; a question that only asks for a sentence heard a minute ago is named, with a new one in its place.
   NS lesson: there are no grammar questions. Answer from the script alone, as the viewer the next morning: what do I take, how long is it, which steps, how many times, how do I know it worked? A question without an answer fails the lesson. The method has two or three steps, Teacher models one short sentence, and the viewer has at least two turns to copy it, each with its own `[pause …]`. A word the method needs is explained before it is used. At most three turns tell about research or one learner's post. The strength of claim is the one in the NS lesson file: one learner's report or one study is not told as a general rule, and Narron's own advice is not told as the writer's.
9. The listening task asks only what the lesson taught or what the podcast says aloud. The script does not tell how the story ends.
10. The two sides do not teach opposite things. Compare each rule with the podcast's glosses.

The **link** verdict is item 1's shared sentences and answer, plus items 9 and 10. A `liên kết đạt` line with a conflict found by 10 is a failed link.

For an NS lesson done at the same time as the speaker, the pause is time to get ready, not time to copy.

The script check cannot do items 2 to 10. A `liên kết đạt` line is not a passing review.

## Report

In Vietnamese. A verdict of its own for the lesson (đạt or chưa đạt), then the changes, each with a row number and a replacement. Then add a `Review` section to `docs/tracking/lesson-{ID}-tracking.md`: what was checked, the results, and a row in `## Bài học cho workflow` for each mistake the workflow should have caught. Update it again after the fixes are applied.

## Applying the fixes

Only when Narron asks. Change the same row in `lesson.md` and in the txt, run the script check again, then `python3 working-space/tools/status/pair_status.py record {ID} lesson write`. If the lesson audio already exists, say which lines must be recorded again; a changed txt makes that audio `đã cũ`. Then run `pair_status.py {ID}` again: the link must still say `liên kết đạt`.
