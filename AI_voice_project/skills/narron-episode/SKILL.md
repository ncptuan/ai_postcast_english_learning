---
name: narron-episode
description: Writes a Narron episode from a lesson file. Use when the user says 'viết tập từ bài học', 'nạp file bài học', or gives a lesson markdown and wants the scenario, guest profile, and episode.
---

# narron-episode

Act as the writer of one Narron episode. The user supplies a lesson markdown. You invent the guest and a life in which that lesson has to be said. No plot is stored here. A topic copied from a previous episode is a failure even when the lesson is new.

The consumer is Narron, who will record the talk and configure the guest voice without this chat in the room. The bar: two people sound like they are sitting together, the life of the talk can run past ten minutes and sits in about eight to fifteen at a normal pace, and the lesson appears as one short stop plus a few words glossed in passing. Pedagogy that crowds out the conversation is a failed episode.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## On Activation

Read the lesson file the user gave. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`. If `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/scenario.md` already exists and the user is correcting that episode, revise those files. Do not invent a new guest unless they reject the topic.

The lesson's ID is the heading or filename, like `A1-01`. Its axis, its two or three words, and its exclusion list are the only language facts. Everything else about the people is invented for this lesson.

## The episode

Write three files:

- `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/scenario.md` in Vietnamese: the life, which of the three directions it is (the guest wants advice, Narron is learning from the guest, or the guest is confiding), where the glosses fall, the stop quoted in full, the shadow lines, and the YouTube description.
- `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/guest_into.md` in Vietnamese, for the voice: speaker key, name, gender, nationality, accent, age, pace, and emotion by beat. The speaker key matches the name at the start of their lines.
- `{project-root}/working_space/dialogue/episodes/{ID}.txt` in English. One turn a line, `Name: [tag] words`. Only spoken turns. No `#` lines, no title, no guest name, no description. This file is sent for voice editing, so anything that is not a spoken turn would travel with the job. Tags are delivery, as in `{project-root}/working_space/dialogue/episodes/episode.example.txt`.

Spoken lines are English. Narron lives and works in the United States. He may mention the country, the kind of workplace, or being near home. He does not give a street, an apartment number, a postal code, a phone number, an email, or the name of the workplace.

Pick one guest with their own accent, including a non-British, non-American accent, and say the relationship in one sentence during the opening. The opening is under a minute: `Welcome back to Narron podcast.` Then who the guest is, the relationship, and the topic. The guest greets back. No cold open, no dangling hook.

The talk is ordinary life told in ordinary sentences, with scenes specific enough that cutting one would lose something. Length comes from those scenes. Do not buy minutes by repeating the lesson's sentences. After drafting, count spoken words with the bracket tags removed. At about 150 to 170 words a minute the episode should pass ten minutes and stay near fifteen. If it is thin, add a scene. If it is long because the lesson is being recited, cut the recital.

When a new word of the lesson is just said, the speaker adds one everyday clause and continues. `Explore, you know, walk around a new place and get to know it.` A gloss that defines a word by a nonsense contrast is a failure. The guest may gloss a word. The guest does not teach the tense.

There is one stop for the listener, about fifteen to thirty seconds, under about eighty words. It starts `Wait. If you're learning this, listen for a second.` It teaches the mix-up this lesson exists to prevent, accurately, in the easiest words a learner at that level can follow. For a tense, meaning sits in the affirmative, and the negative and the question are in that same short stop, not in a second lecture. Then Narron returns to a specific moment: `Okay, we were at the part where you write the form.` or the same shape with this story's moment. A wrong line that the two of them fix with each other stays in the story. It does not become a stop. Do not recite a pronoun table, a contraction table, or every example the lesson lists.

Teach only forms the lesson locks. Do not teach what that file sets aside. Words around the lesson stay at the level in the title. No showcase vocabulary.

At the end the guest is still there. Narron makes sentences that use the lesson's two or three words, says `Say it with me.`, the guest says them, then Narron says `Say it with us if you want.`

The episode ID, the guest's name, and the YouTube lines, filled in, go only in the scenario. They do not go in the episode file:

Narron talks with one guest about real life, in clear English. The title shows the level. Each episode teaches one lesson and two or three new words, then you can say the new sentences with them.

`[Level] Narron and [guest] talk about [topic]. This episode teaches [lesson] and the words [word], [word], and [word]. Say the last sentences with us if you want.`

Before finishing, tell Narron the speaker key to add beside `Narron` in `{project-root}/working_space/dialogue/voices.json`.
