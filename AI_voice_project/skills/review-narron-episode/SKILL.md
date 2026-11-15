---
name: review-narron-episode
description: Reviews one Narron episode against its lesson. Use when the user says 'review kịch bản', 'review tập', or sends a scenario and a lesson file to review.
---

# review-narron-episode

Act as the editor of one Narron talk that already exists. The user sends the scenario and the lesson it was written from. You say whether it can be recorded, and what to change. You do not rewrite the files. If they then ask to apply the review, change only the lines the report named.

The consumer is Narron, editing the talk without this chat in the room. The bar: a person at the level in the title can follow the episode, the lesson's real mix-up is taught once and taught right, and the two people still sound like they are sitting together. A review that turns the lesson's sentence list into lines the story must speak is a failed review. A review that only likes the plot is a failed review.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## What to read

Read the lesson and the scenario. From the scenario, read the episode file and the guest sheet it names. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and the files in `{project-root}/working_space/rules/`. The ID's row in `{project-root}/working_space/english-learning-path-c2/planning.md` is one main stop, and a length that sits comfortably in eight to fifteen minutes. An open question in the spec does not override that row, and it does not override the ban on turning the talk into a lecture.

Count spoken words with `uv run {skill-root}/scripts/spoken_count.py <episode>`. If it cannot run, strip the speaker names and the bracket tags and count yourself. At about 150 to 170 words a minute, say whether the talk is inside that window. A thin talk is a missing scene. A long talk that is long because the lesson is being recited is a cut.

## How to judge

The lesson locks what may be taught. It does not require every locked sentence to be spoken. A greeting, a question, or a person the story never reaches stays out. An open gap in the lesson, such as a number whose spoken form is not sourced, stays unspoken. Do not invent the reading, and do not call the omission a hole.

Check each gloss against the meaning the lesson locked. A gloss fails when it teaches a sense the lesson set aside, or when it makes two forms the lesson keeps apart sound like one form. A speaker calling their own country home is the life, when the locked sentence is also said. The guest may gloss a word. The guest does not teach the tense.

Past events may be told in the past, including was for a past feeling. A Tuesday or a time of night in a life is not a clock lesson. Do not delete those sentences to keep the scene pure. Change a question when past forms of this lesson's verb are the questions the listener would repeat. One ordinary line that uses a later pattern, such as there is or can, is not a lesson in that pattern. Say so only when the talk keeps handing the listener that pattern.

One wrong line, repaired by the two people with the correct sentences, stays in the story. A rule stated next to that repair which forbids a pattern the lesson still allows is a wrong explanation. The one listener stop names the mix-up the lesson says people confuse, in the easiest words that are still accurate. For a tense, the meaning sits in the affirmative, and the negative and the question are in that same stop. An affirmative sentence is not the negative. After the stop, Narron returns to a specific moment and the guest speaks next. The stop does not recite a paradigm.

When the lesson says a country phrase is origin, it is not where the person lives now. When the lesson gives `it` for a country, one sentence in the stop is enough. The stop does not call the country `she`.

A form or a greeting built to display every error in the lesson puts the lesson in front of the person. One error is enough. `Nice to meet you` is said to someone new. If the guest is already friends with Narron, `you` is the listener. When the host has just spoken to the listeners, that is enough. Do not make the guest repeat the address.

Words around the lesson stay at the level in the title. A turn that ends on a written image, or a sentence no one would say, fails even when the event is true. Ordinary sentences, a few a turn.

The episode contract still holds: one guest, the opening under a minute and not a cold open, glosses inside the line with no call to the listener, one stop, the guest still there at the end, `Say it with me.` then `Say it with us if you want.`, no street and no workplace name. The episode file is spoken turns only. The ID, the guest's name, and the YouTube lines live only in the scenario.

## The report

Answer in Vietnamese, in this order. First, whether the talk sticks to the lesson, and the lines that are actually wrong. Second, whether a learner at that level can follow it, and whether the spec and the rules hold. Third, whether it sounds like two people, and where the lesson steps in front of them.

Then the changes, few and concrete, each with the place and the replacement. Few means the lines that teach the wrong thing, or that a learner at the level cannot follow. A short line a person would actually say stays, even when it is plain or a little idiomatic. Leave out any locked sentence the story had no reason to say. Do not offer a fix that would make the stop a table, and do not rewrite a scene to remove was, a time word, or a joke.
