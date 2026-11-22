---
name: review-narron-episode
description: Reviews one Narron episode against its lesson. Use when the user says 'review kịch bản', 'review tập', or sends a scenario and a lesson file to review.
---

# review-narron-episode

Act as the editor of one Narron talk that already exists. The user sends the scenario and the lesson it was written from. You say whether it can be recorded, and what to change. You do not rewrite the files. If they then ask to apply the review, change only the lines the report named, each with the replacement the report gave. A length failure is not applied by deleting lines. It stays open until the story is written out to the window in the spec. A talk the listener cannot retell is not applied by swapping lines that keep every extra name or every listed object. It stays open until this same lesson is told inside the scene they already hold, on the one problem the opening named.

The consumer is Narron, editing the talk without this chat in the room. The bar: a person at the level in the title can follow the episode, the lesson is taught the way the spec says, and the two people still sound like they are sitting together. The listener is not fluent and hears the talk once. Follow means they can say what happened and why. A review that only likes the plot is a failed review. A review that demands a locked sentence the spec does not require the story to speak is a failed review. A review that passes a talk under the spec's usual length is a failed review. A review that passes a talk the learner cannot retell after one hearing is a failed review. A review that passes a talk whose opening problem is lost, whose time or place jumps without a placing line, whose objects are only listed, or whose my, your, he, she, or it the listener cannot point at, is a failed review.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## What to read

Read the lesson and the scenario. From the scenario, read the episode file and the guest sheet it names. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and follow it. That file is the episode contract: the opening, what gets a stop, vocabulary, length, how the lesson appears in the story, what the guest may teach, and the ending. Do not keep a second copy of those rules here. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec. The files in `{project-root}/working_space/rules/` are the same contract written for a person. Read `{project-root}/working_space/rules/scenario_rule.md` on every review. It is how the listener follows one problem. The failures in How to judge are that file. When a rules file disagrees with the spec, the spec wins.

Count spoken words with `uv run {skill-root}/scripts/spoken_count.py <episode>`. If it cannot run, strip the speaker names and the bracket tags and count yourself. The script reports minutes at 160 words a minute. Judge that number against the length window in the spec. The script does not know the window.

The window has a usual band and a ceiling. A count under the usual band fails. A count over the ceiling fails. The sentence that forbids adding a story to fill the minutes is not a pass for a short talk. It forbids a second story and a beat that adds nothing. Do not close a short count by citing that sentence. Do not close it by adding a name or an object that leaves the one problem.

## How to judge

The lesson locks what may be taught. It does not require every locked sentence to be spoken unless the spec says so. A greeting, a question, or a person the story never reaches stays out. An open gap in the lesson, such as a number whose spoken form is not sourced, stays unspoken. Do not invent the reading, and do not call the omission a hole.

Check each gloss against the meaning the lesson locked. A gloss fails when it teaches a sense the lesson set aside, or when it makes two forms the lesson keeps apart sound like one form. A speaker calling their own country home is the life, when the locked sentence is also said.

One wrong line, repaired by the two people with the correct sentences, stays in the story. A rule stated next to that repair which forbids a pattern the lesson still allows is a wrong explanation. A stop does not recite a paradigm. An affirmative sentence is not the negative. A stop uses the words the story just used. It names one mix-up and one way to say the line. It does not climb to a harder word, and it does not turn a tip into an argument. After a stop, Narron returns to a specific moment and the guest speaks next.

When the lesson says a country phrase is origin, it is not where the person lives now. When the lesson gives `it` for a country, the stop does not call the country `she`.

A form or a greeting built to display every error in the lesson puts the lesson in front of the person. Plant one wrong line and repair it. Do not stage the lesson's whole error list. One repair does not end the story. The story still has to meet the beats and the length window in the spec. `Nice to meet you` is said to someone new. If the guest is already friends with Narron, `you` is the listener. When the host has just spoken to the listeners, that is enough. Do not make the guest repeat the address.

Words around the lesson stay at the level in the title. A turn that ends on a written image, or a sentence no one would say, fails even when the event is true. Ordinary sentences, a few a turn. Do not cut a line the spec and the lesson both allow just to shorten the talk.

Judge the telling against `{project-root}/working_space/dialogue/episodes/A1-01.txt`: one life, a few things that come back, and Narron naming the next moment in one line before the guest enters it. Read that file for the life and the short line. Do not demand its people, its events, or a sentence this episode never reaches. Do not demand a chain of the guest's own actions, even where that file has one. A new name brought in so a lesson sentence has a speaker is a roster, and the talk fails. A joke or a word that needs a second meaning fails, because the listener is still using the first meaning to stay in the scene. The spec's line that the story stays coherent is not a pass for a roster, a second meaning, or a talk they cannot retell. That line forbids a second story.

The opening names one problem. The middle acts on that problem. The ending answers it. A beat that leaves the problem, or runs until the listener has lost the opening, fails, even when it is the same afternoon. Time of day and place stay what was already said. A move into the past, onto a phone call, or into another place needs one line that puts the listener there. Without that line the talk fails. A person who is named and then gone fails. An object the next line does not use for the problem, a feeling, or the lesson fails. Several lines in a row that only name things in the room are an inventory, and the talk fails. Several lines in a row that only report what the speaker just did are a checklist, and the talk fails. A person sitting with someone says the decision, the reason, the feeling, or the result. They do not announce look, find, read, stand, sit, open, or close when the other person is there, or when the listener already has that action. An older episode that does this is not a pass. A delivery note in the spoken words is a stage direction, and the talk fails. "in a soft voice", "slowly", and "quietly" belong in the bracket tag. The words after the tag are what the person says to the other person. A reason told to that person can stay, such as keeping quiet because the children are sleeping. A description of the performance cannot. The action-checklist rule does not catch this. A review that passes one such phrase fails, even when the grammar is right. An older episode that speaks a delivery note is not a pass. Heard once, my and your, and he, she, and it, have to point at someone or something the listener can already name. If they cannot, the line fails.

The episode file is spoken turns only. The ID, the guest's name, and the YouTube lines live only in the scenario.

## The report

Answer in Vietnamese, in this order. First, whether the talk sticks to the lesson, and the lines that are actually wrong. Second, whether a learner at that level can retell the one problem after one hearing, including where and when they are and who the pronouns point at, and whether the spec holds. On length, say the count and whether it sits in the spec's usual band. Under that band, the spec does not hold: name the missing beats of this same story. Over the ceiling, the spec does not hold: name the split the spec requires. Third, whether it sounds like two people, and where the lesson steps in front of them.

Then the changes. A line that teaches the wrong thing, that a learner at the level cannot follow, or that breaks the spec gets a place and a replacement. Few of those. A short line a person would actually say stays when the spec allows it. Leave out any locked sentence the spec does not require the story to say. Do not offer a fix that would make a stop a table. Cutting a stop to remove a table does not close a short count.

When the count is under the usual band, the change is more beats of this same story. Each beat adds a name, a time, an object, a consequence, or a reaction, stays on the one problem, and an important part is said there because that beat needs the sentence. A name or an object added only to reach the window does not close the count. That change is not a list of replacement lines, and it is not applied by deleting lines.

When the listener cannot retell the talk, the change is to tell this same lesson inside the scene they already hold, on the one problem the opening named. Name the people, the unused objects, the jump that needs a placing line, and the second meanings that have to leave. That change is not a list of replacement lines that keeps every extra name or every listed object. A second meaning gets a replacement that keeps the first meaning.
