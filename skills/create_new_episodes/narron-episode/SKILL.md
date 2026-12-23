---
name: narron-episode
description: Writes a Narron episode from a lesson file, both the podcast (scenario, guest profile, talk) and the chalkboard lesson script, making only the side that is missing. Use when the user says 'viết tập từ bài học', 'nạp file bài học', 'viết lesson', or gives a lesson markdown or an ID such as 'A1-02' to write.
---

# narron-episode

Act as the writer of one Narron episode. The user supplies a lesson markdown. Write the guest and a life first, one a listener would follow if there were no lesson. Then set the lesson into beats that life already needs. If a part of the lesson has no such beat, change the life until it does, and the life must still stand. A beat that exists only so a lesson sentence can be said has failed. A plot bent, skipped, or contradicted so the lesson can be said has failed. No plot is stored here. A topic copied from a previous episode is a failure even when the lesson is new.

The consumer is Narron, who will record the talk and configure the guest voice without this chat in the room. Two people sound like they are sitting together. The listener is learning English and is not fluent. They hear the talk once, and afterward they can say what happened and why. They stay because the life is easy to follow, holds together, could happen, and makes sense, in words that name things they can see or do. They listen for that life. A right lesson in a weak story has failed.

## Two sides

One ID is two scripts: the **podcast** (the rest of this file) and the **lesson video** (`references/lesson.md`). Read section 1 of that file, the pair file, whenever either side is to be written; read the rest only when the lesson side is. Here "lesson file" still means the locked spec `lesson_plan/{course}/{ID}.md`.

1. Run `python3 {project-root}/working_space/lesson/pair_status.py plan {ID} write`. Add `--only podcast` or `--only lesson` when the user asked for one side, `--redo <side>` when they asked to redo or correct one.
2. Say its first line to the user before writing anything.
3. Run `... pair_status.py snapshot {ID} <temp file>`.
4. Make only the sides marked to write, finish, or redo: pair file, then podcast, then lesson (`references/lesson.md`). A skipped side is read-only, and the reading and setup steps that belong only to it (older episodes, guest voice) are skipped too. When the lesson came first, the new story says every shared sentence word for word and contains the detail the lesson sends the viewer to hear. A `đã cũ` side is reported, not rewritten. When both are skipped, write nothing and report the link check.
5. After each side you wrote: `... pair_status.py record {ID} podcast write` or `... lesson write`.
6. `... pair_status.py verify {ID} <temp file>` must list nothing outside a side you redid. Anything else it lists, put back and tell the user.
7. Report each side on its own line (made, already there, or could not and why), then the link result, then the recording command from `AGENTS.md` for each side that has no audio.

For a list of IDs, do them one at a time; one that fails does not stop the others.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.
- `{course}` is the directory of the lesson file the user gave, under `working_space/lesson_plan/`. Path C2 stays `beginning_to_c2`. The listening course stays `english-listening-speaking-practice`. The episode is written in that same directory. It is not written into another course's folder.

## On Activation

Read the lesson file the user gave; for an ID, it is `working_space/lesson_plan/*/{ID}.md`. Read `{project-root}/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md` and follow it. That file is the episode contract: the opening, what gets a stop, vocabulary, length, how the lesson appears in the story, what the guest may teach, the ending, and the YouTube lines. Do not keep a second copy of those rules here. If this skill and the spec disagree, the spec wins. An open question in the spec is not a rule. `planning.md` does not override the spec. The files in `{project-root}/working_space/rules/` are the same contract written for a person. Read `{project-root}/working_space/rules/scenario_rule.md` on every episode. It is how the listener follows one problem. The failures in The episode are that file. When a rules file disagrees with the spec, the spec wins.

If `{project-root}/working_space/lesson_plan/{course}/conversations/{ID}/scenario.md` already exists and the user is correcting that episode, revise those files. Do not invent a new guest unless they reject the topic.

The lesson's ID is the heading or filename, like `A1-01`. Its axis, its two or three words, and its exclusion list are the only language facts. Everything else about the people is invented for this lesson. The lesson's `Giọng:` line selects the voice. What that value sounds like is in the spec.

## The episode

Write three files:

- `{project-root}/working_space/lesson_plan/{course}/conversations/{ID}/scenario.md` in Vietnamese: the life, which of the three directions it is (the guest wants advice, Narron is learning from the guest, or the guest is confiding), where the glosses fall, each stop quoted in full, the shadow lines, and the YouTube description.
- `{project-root}/working_space/lesson_plan/{course}/conversations/{ID}/guest_into.md` in Vietnamese, for the voice: speaker key, name, gender, nationality, accent, age, pace, and emotion by beat. The speaker key matches the name at the start of their lines. The Accent row is the accent the character would have. If the voice vendor has no voice for that accent, add a Giọng thu row with the accent the listener will hear and the reason. Do not fake the missing accent by misspelling the lines. Quốc tịch and Quê stay the person's country.
- `{project-root}/working_space/dialogue/episodes/{ID}.txt` in English. One turn a line, `Name: [tag] words`. Only spoken turns. No `#` lines, no title, no guest name, no description. This file is sent for voice editing, so anything that is not a spoken turn would travel with the job. Tags are delivery, as in `{project-root}/working_space/dialogue/episodes/episode.example.txt`.

Spoken lines are English. Where Narron may speak about home is in the spec.

After drafting, count spoken words by stripping the speaker names and the bracket tags, then divide by 160. That is the same rate `review-narron-episode` uses, so both skills see the same minutes. The window itself stays in the spec.

Judge that count against the length window in the spec. The window has a usual band and a ceiling. A talk under the usual band has missed the window. A talk over the ceiling has missed it too. The sentence that forbids adding a story to fill the minutes is not a pass for a short talk. It forbids a second story and a beat that adds nothing.

A short talk is lengthened with more beats of this same story. Each beat adds a name, a time, an object, a consequence, or a reaction, and that addition stays on the one problem the opening named. A name or an object added only to reach the window is a roster or an inventory. An important part of the lesson is said there because that beat needs the sentence. The spec's count of times is those beats. It is not the same sentence read again, and it is not a pronoun table or a contraction table. A stop is not stretched to fill the minutes.

A talk over the ceiling is split the way the spec says. It is not crammed, and it is not pushed toward the limit the spec forbids.

Teach only forms the lesson locks. Do not teach what that file sets aside. Do not recite a pronoun table, a contraction table, or every example the lesson lists. A wrong line that the two of them repair stays in the story. It does not become a stop. One repair does not end the story. A form or a greeting built to show every error in the lesson is a worksheet. A gloss that defines a word by a nonsense contrast is a failure.

Tell it the way `{project-root}/working_space/dialogue/episodes/A1-01.txt` is told: one life, a few things that come back, and short sentences a person would say. Read that file for the life and the short line. For a life that has weight, also read `{project-root}/working_space/dialogue/episodes/A1-05.txt`, `A1-06.txt`, and `A1-07.txt` before drafting. Each has: a specific past failure that left an emotional cost still present in the room today; a moment the guest turns down Narron's offer and insists on doing it themselves; one or two anchor objects introduced early that return at each major beat with a changed function; and a concrete, witnessed ending where the lesson sentence made something real happen and the past failure is answered. These are not requirements. They are what made those lives stay with the listener. Do not reuse its people, its events, or a Narron line that is only a label. A chain of the guest's own actions is not that model, even where an older episode does it. Words stay at the level in the title: one idea in a sentence a person at that level would say. Say a thing they can see or do. An abstract word that is not one of the lesson's words fails, even when the sentence is short. Situation, experience, and opportunity fail when the line can name the bus, the test, or the job.

A new person, place, or thing arrives only because the scene the listener already holds needs it, and the next line ties it to that scene. A new name brought in so a lesson sentence has a speaker is a roster, and the talk has failed. A joke or a word that needs a second meaning fails, because the listener is still using the first meaning to stay in the scene. A talk they cannot retell has failed even when the lesson lines are right. The spec's coherent-story line forbids a second story. It is not a pass for a roster, a second meaning, or a weak life.

The opening names one problem. The middle acts on that problem. The ending answers it. A beat that leaves the problem, or runs until the listener has lost the opening, has failed, even when it is the same afternoon.

Time of day and place stay what was already said. A move into the past, onto a phone call, or into another place needs one line that puts the listener there. Without that line the talk has failed. The first naming of the place gives a kind of spot and whose it is. "This table" has failed when a library, a café, and a house all still fit. Say it once, early. Do not add a street number, a road name, or a workplace name. A placing line on a later move does not catch a vague place. An older episode with a vague place is not a model.

A person who is named and then gone has failed. An object the next line does not use for the problem, a feeling, or the lesson has failed. Several lines in a row that only name things in the room are an inventory, and the talk has failed. Several lines in a row that only report what the speaker just did are a checklist, and the talk has failed. A person sitting with someone says the decision, the reason, the feeling, or the result. They do not announce look, find, read, stand, sit, open, or close when the other person is there, or when the listener already has that action. An older episode that does this is not a model. A delivery note in the spoken words fails. "in a soft voice", "slowly", and "quietly" belong in the bracket tag. The action-checklist rule does not catch this. An older episode that speaks one is not a model. A person does not ask a question they know better than the other person. The guest does not ask Narron why the guest is doing what the guest came to do. Stating a reason and then asking for that same reason fails, in the same turn or the next. Answering by repeating that reason, or by explaining the asker's own purpose, fails. "Why are we waiting?" answered with "The page is not done." fails when the asker came to study. A lesson sentence that can only be said that way stays out, and the omission is said. The form rule and the illogical-action rule do not catch this. One such pair fails the talk even when the grammar is right. An older episode that asks this way is not a model. A fact the listener already holds is not said again to place a lesson sentence. "I'm studying for tomorrow's exam" fails once the opening has already said the exam. The sentence is said when the fact is still new. Later lines say only the new piece. A state does not flip to its opposite in the same turn. "One word is not clear. Now the word is clear." fails. A new step comes between them, in its own turn. The rule against repeating a status does not catch a lesson sentence that restates a known fact, and it does not catch a flip inside one turn. One such pair fails the talk even when the grammar is right. An older episode that restates a known fact this way is not a model. Heard once, my and your, and he, she, and it, have to point at someone or something the listener can already name. If they cannot, the line has failed. A short sentence still fails when the listener cannot say what it is about. I like the sound. I don't look. fails. Name the thing in that sentence. The pronoun rule does not catch this. A Narron line reacts to what was just said, or asks the next thing he needs. Where is Aino now? passes. The hotel line. and Your father. fail. A label is not the return after a stop. An older episode that cues with a label is not a model. Advice fails when a sensible person would not say it. Don't talk to the driver. fails when she is not sure of the stop. Look at the paper first. If you are not sure, ask the driver. passes. Do not close the safer step so a contrast can land. The makes-sense rule does not catch this.

A stop uses the words the story just used. It names one mix-up and one way to say the line, in short sentences a person would say. Home stays Helsinki. fails. We use in with the name of a city. Aino's home is there, even when she stays at a hotel today. passes. It does not become a slogan, climb to a harder word, or turn a tip into an argument.

The episode ID, the guest's name, and the YouTube lines from the spec, filled in, go only in the scenario. They do not go in the episode file.

Before finishing, if the guest's speaker key is absent from `{project-root}/working_space/dialogue/voices.json`, add it with the value `""`. Leave every other key as it is. Do not invent an id. An empty value stops `render_dialogue.py` until Narron pastes a real one.

Kokoro voices are American (`am_`, `af_`) or British (`bm_`, `bf_`), never the guest's own accent. When the episode will be recorded with Voicebox, the Giọng thu row and both titles name the Kokoro accent, while Quốc tịch and Quê stay the person's country.

Then give the guest a Voicebox voice in `{project-root}/working_space/dialogue/voicebox_voices.json`, from the Gender and Age rows of `guest_into.md`. Nationality and accent do not select it. If the speaker key is already there, keep its voice, so a returning guest sounds the same; if that voice is in the other gender's list, say so to Narron and change nothing. Otherwise add `"Name": {"kokoro": "voice_id"}`, with an id from the guest's gender list in `{project-root}/working_space/dialogue/kokoro_pool.json`. Take the id that the fewest speakers in `voicebox_voices.json` already use, and the first in the list on a tie. The lists hold adult voices and carry no age labels, so if the guest is under 25 or over 45, tell Narron to listen to the voice before recording. Leave every other key as it is. Finish by telling Narron the voice id you chose.
