# Reviewing the lesson side

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. The story tests in this skill (life, two people, stops) do not apply to the lesson. It is a lecture.

Read `episodes/scenario/{ID}/pair.md`, `lesson.md`, `episodes/scenario/{ID}/script/{ID}-lesson.txt`, the lesson file, and the podcast txt. Paths are under `{project-root}/working-space/`.

## Checks, in order

1. Run `python3 working-space/tools/status/pair_status.py {ID}`. Report every problem it lists: table and txt differ, word count, pauses, a shared sentence missing, the answer said aloud. Do not count these by hand.
2. Go through the lesson file item by item. Each rule and example in the script is in that file. List items the script should teach and does not.
3. No sentence that is easy but wrong. No rule that forbids something the lesson file allows.
4. With the sound off, the Bảng column alone still gives the main idea.
5. Each picture matches its explanation.
6. The board writes only words Narron says, outside the recap.
7. Grammar lesson: a learner at that level can answer the three questions from this video alone. Answer each one yourself using only what the script taught.
   NS lesson: there are no grammar questions. The method has two or three steps, Narron models one short sentence, and the viewer has two turns to copy it, each with its own `[pause …]`. The strength of claim is the one in the NS lesson file: one learner's report or one study is not told as a general rule.
8. The listening task asks only what the lesson taught or what the podcast says aloud. The script does not tell how the story ends.
9. The two sides do not teach opposite things. Compare each rule with the podcast's glosses.

The **link** verdict is item 1's shared sentences and answer, plus items 8 and 9. A `liên kết đạt` line with a conflict found by 9 is a failed link.

For an NS lesson done at the same time as the speaker, the pause is time to get ready, not time to copy.

The script check cannot do items 2 to 9. A `liên kết đạt` line is not a passing review.

## Report

In Vietnamese. A verdict of its own for the lesson (đạt or chưa đạt), then the changes, each with a row number and a replacement. Then add a `Review` section to `docs/tracking/lesson-{ID}-tracking.md`: what was checked, the results, and a row in `## Bài học cho workflow` for each mistake the workflow should have caught. Update it again after the fixes are applied.

## Applying the fixes

Only when Narron asks. Change the same row in `lesson.md` and in the txt, run the script check again, then `python3 working-space/tools/status/pair_status.py record {ID} lesson write`. If the lesson audio already exists, say which lines must be recorded again; a changed txt makes that audio `đã cũ`. Then run `pair_status.py {ID}` again: the link must still say `liên kết đạt`.
