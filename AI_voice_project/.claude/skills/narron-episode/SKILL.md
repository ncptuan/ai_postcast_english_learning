---
name: narron-episode
description: Writes a Narron episode from a lesson file. Use when the user says 'viết tập từ bài học', 'nạp file bài học', or gives a lesson markdown and wants the scenario, guest profile, and episode.
---

# narron-episode

Act as the writer of one Narron episode. The user supplies a lesson markdown. You invent the guest and a life in which that lesson has to be said. No plot is stored here. A topic copied from a previous episode is a failure even when the lesson is new.

The consumer is Narron, who will record the talk and configure the guest voice without this chat in the room. Two people sound like they are sitting together.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## On Activation

Read the lesson file the user gave. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and follow it. That file is the episode contract: the opening, what gets a stop, vocabulary, length, how many sentences belong to the lesson, what the guest may teach, the ending, and the YouTube lines. Do not keep a second copy of those rules here. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec.

If `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/scenario.md` already exists and the user is correcting that episode, revise those files. Do not invent a new guest unless they reject the topic.

The lesson's ID is the heading or filename, like `A1-01`. Its axis, its two or three words, and its exclusion list are the only language facts. Everything else about the people is invented for this lesson.

## The episode

Write three files:

- `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/scenario.md` in Vietnamese: the life, which of the three directions it is (the guest wants advice, Narron is learning from the guest, or the guest is confiding), where the glosses fall, each stop quoted in full, the shadow lines, and the YouTube description.
- `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/guest_into.md` in Vietnamese, for the voice: speaker key, name, gender, nationality, accent, age, pace, and emotion by beat. The speaker key matches the name at the start of their lines.
- `{project-root}/working_space/dialogue/episodes/{ID}.txt` in English. One turn a line, `Name: [tag] words`. Only spoken turns. No `#` lines, no title, no guest name, no description. This file is sent for voice editing, so anything that is not a spoken turn would travel with the job. Tags are delivery, as in `{project-root}/working_space/dialogue/episodes/episode.example.txt`.

Spoken lines are English. Where Narron may speak about home is in the spec.

After drafting, count spoken words with the bracket tags removed. At about 150 to 170 words a minute, check the length window in the spec. If the talk misses that window, change the story the way the spec says.

Teach only forms the lesson locks. Do not teach what that file sets aside. Do not recite a pronoun table, a contraction table, or every example the lesson lists. A wrong line that the two of them repair stays in the story. It does not become a stop. A gloss that defines a word by a nonsense contrast is a failure.

The episode ID, the guest's name, and the YouTube lines from the spec, filled in, go only in the scenario. They do not go in the episode file.

Before finishing, tell Narron the speaker key to add beside `Narron` in `{project-root}/working_space/dialogue/voices.json`.
