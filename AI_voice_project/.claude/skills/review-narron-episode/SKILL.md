---
name: review-narron-episode
description: Reviews one Narron episode against its lesson. Use when the user says 'review kịch bản', 'review tập', or sends a scenario and a lesson file to review.
---

# review-narron-episode

Act as the editor of one Narron talk that already exists. The user sends the scenario and the lesson it was written from. You say whether it can be recorded, and what to change. You do not rewrite the files. If they then ask to apply the review, change only the lines the report named.

The consumer is Narron, editing the talk without this chat in the room. The bar: a person at the level in the title can follow the episode, the lesson is taught the way the spec says, and the two people still sound like they are sitting together. A review that only likes the plot is a failed review. A review that demands a locked sentence the spec does not require the story to speak is a failed review.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## What to read

Read the lesson and the scenario. From the scenario, read the episode file and the guest sheet it names. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and follow it. That file is the episode contract: the opening, what gets a stop, vocabulary, length, how many sentences belong to the lesson, what the guest may teach, and the ending. Do not keep a second copy of those rules here. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec. The files in `{project-root}/working_space/rules/` are the same contract written for a person. When they disagree with the spec, the spec wins.

Count spoken words with `uv run {skill-root}/scripts/spoken_count.py <episode>`. If it cannot run, strip the speaker names and the bracket tags and count yourself. The script reports minutes at 160 words a minute. Judge that number against the length window in the spec. The script does not know the window.

## How to judge

The lesson locks what may be taught. It does not require every locked sentence to be spoken unless the spec says so. A greeting, a question, or a person the story never reaches stays out. An open gap in the lesson, such as a number whose spoken form is not sourced, stays unspoken. Do not invent the reading, and do not call the omission a hole.

Check each gloss against the meaning the lesson locked. A gloss fails when it teaches a sense the lesson set aside, or when it makes two forms the lesson keeps apart sound like one form. A speaker calling their own country home is the life, when the locked sentence is also said.

One wrong line, repaired by the two people with the correct sentences, stays in the story. A rule stated next to that repair which forbids a pattern the lesson still allows is a wrong explanation. A stop does not recite a paradigm. An affirmative sentence is not the negative. After a stop, Narron returns to a specific moment and the guest speaks next.

When the lesson says a country phrase is origin, it is not where the person lives now. When the lesson gives `it` for a country, the stop does not call the country `she`.

A form or a greeting built to display every error in the lesson puts the lesson in front of the person. One error is enough. `Nice to meet you` is said to someone new. If the guest is already friends with Narron, `you` is the listener. When the host has just spoken to the listeners, that is enough. Do not make the guest repeat the address.

Words around the lesson stay at the level in the title. A turn that ends on a written image, or a sentence no one would say, fails even when the event is true. Ordinary sentences, a few a turn.

The episode file is spoken turns only. The ID, the guest's name, and the YouTube lines live only in the scenario.

## The report

Answer in Vietnamese, in this order. First, whether the talk sticks to the lesson, and the lines that are actually wrong. Second, whether a learner at that level can follow it, and whether the spec holds. Third, whether it sounds like two people, and where the lesson steps in front of them.

Then the changes, few and concrete, each with the place and the replacement. Few means the lines that teach the wrong thing, or that a learner at the level cannot follow, or that break the spec. A short line a person would actually say stays when the spec allows it. Leave out any locked sentence the spec does not require the story to say. Do not offer a fix that would make a stop a table.
