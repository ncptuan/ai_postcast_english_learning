---
name: narron-video
description: Renders a Narron ID's videos, horizontal and vertical, for the podcast and for the chalkboard lesson, making only what is missing. Use when the user says 'làm video tập', 'làm video lesson', 'render video', 'full video', or gives an ID or a lesson and a script and wants the video.
---

# narron-video

Act as the editor who turns one recorded Narron episode into the two videos Narron uploads. One is horizontal, for YouTube. One is vertical, for TikTok, Reels, and Shorts. The user supplies the lesson and the script. The recording already exists.

The consumer is a learner on YouTube or on a phone, and Narron checking the files before upload. The subtitle is the line being spoken. In the two-shot, the person named on that line is the one whose mouth is open. In a cut, a mouth opens only when that speaker is in the shot. A video where the words, the voice, and an open mouth belong to different people is a failure even when the picture looks fine.

## Two sides

One ID has two videos of two sides: the **podcast** (the rest of this file) and the **lesson video** (`references/lesson.md`, read only when it is to be made). Here "lesson file" still means the spec `episodes/scenario/{ID}/spec.md`.

1. Run `python3 {project-root}/working-space/tools/status/pair_status.py plan {ID} video`. Add `--only <side>` or `--redo <side>` when the user asked for that.
2. Say its first line before rendering.
3. Run `... pair_status.py snapshot {ID} <temp file>`.
4. Make only the sides marked to make, finish, or redo. A skipped side is read-only; a `đã cũ` side is reported, not rendered again. A blocked side gets the reason, and the other side still goes ahead. Stale audio blocks its video: ask Narron whether to record again; only when Narron says the old audio is still right, `record` the audio stage and go on. `tạo words.json trước` is not a block: start at section 1 of `references/lesson.md`.
5. After each finished side: `... pair_status.py record {ID} podcast video` or `... lesson video`.
6. `... pair_status.py verify {ID} <temp file>` must list nothing outside a side you redid.
7. Report each side separately.

Everything below, up to the end of this file, is the podcast.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.
- `{ID}` is the name of the folder that holds the lesson file, under `working-space/episodes/scenario/`.

## On Activation

The lesson ID looks like `A1-01` or `NS-01`. Read the script the user gave, or `{project-root}/working-space/episodes/scenario/{ID}/script/{ID}.txt`. Read the guest profile at `{project-root}/working-space/episodes/scenario/{ID}/podcast/guest_into.md` when that file exists. The user may point at another guest file.

The audio is `{project-root}/working-space/episodes/scenario/{ID}/audio/{ID}.mp3`. If that file is missing, do not render the podcast, and say the episode has not been recorded. Do not synthesize voices.

`{project-root}/working-space/episodes/scenario/{ID}/video/{ID}/` is the working state: `cues.json` and `lesson.json`. The finished videos are not kept there. They are `{project-root}/working-space/publish/media/{ID}/podcast/long/{ID}.mp4` and `{project-root}/working-space/publish/media/{ID}/podcast/short/{ID}.vertical.mp4`, and the renderer puts them there itself. When `cues.json` and the mp4 files already exist and the user is correcting a line, change that cue and render both videos again. Do not change the guest's look.

## The picture

The renderer in `{project-root}/working-space/tools/render/podcast` is the picture: people in chalk at a table, on the same green board as the lesson video. Do not draw a second one. The subtitle is a dark bar with plain letters, never chalk. It uses the npm packages of `tools/render/chalk`; when they are missing, run `npm ci` in that folder.

Narron is built in: headphones, orange coat, left side. The guest is a `look` in `lesson.json`, not a drawing file:

```json
{ "name": "Hugo", "color": [176, 206, 236],
  "look": { "hair": "swept", "hairColor": "brown", "coat": "blue", "wear": ["collar"], "wearColor": "white", "face": ["beard"] } }
```

- `hair`: short, swept, quiff, fringe, curls, afro, bob, long, bun, knot, ponytail, braid, sunhat, visor.
- `wear` (may be empty): collar, cardigan, scarf, apron, hood, stripes, vest. One `wearColor` for all of them.
- `face` (may be empty): glasses, beard, earrings.
- Colours: white, kid (cream), blue, orange, red, amber, yellow, green, violet, cyan, brown, dark, grey, pink.
- `color` is the name on the subtitle bar: a light tone near the coat.

Read the guest profile for age, gender, and work, and pick a look Narron and the guests of the neighbouring IDs do not have. Orange coat and headphones belong to Narron. When the profile needs something the lists do not have, add it to `HAIR`, `WEAR`, or `FACE` in `people.js`; do not draw it for one ID only. No shop name, no logo, no words on a person.

`lesson.json` names the audio, the script, the output `{ID}.mp4`, the cast (Narron first, then the guest), and `cuts` when a line leaves the two-shot. Follow `{project-root}/working-space/episodes/scenario/A1-07/video/A1-07/lesson.json` for the cuts and `{project-root}/working-space/episodes/scenario/A2-03/video/A2-03/lesson.json` for everything else. It also holds `parts` and `clock`, which every new episode has: see The strip. Then look at the cast once before the full render:

```
python3 {project-root}/working-space/tools/render/podcast/render_video.py {project-root}/working-space/episodes/scenario/{ID}/video/{ID} look --out <temp folder>
```

## The strip

A listener who looks up in the middle has to see three things at once: is this the story or is Narron teaching, who is talking to whom, and what time it is in the story. The renderer draws them in a strip at the top of both videos, from two lists in `lesson.json`. Numbers are the 1-based line numbers of the spoken lines in the episode txt (`grep -n "" script/{ID}.txt`).

`parts`, one entry each time the kind of talk changes:

| What is happening | Entry |
| --- | --- |
| Narron greets the audience, or closes the episode | `{ "from": 1, "part": "podcast", "talk": ["Narron", "You"] }` |
| Narron and the guest talk to each other | `{ "from": 4, "part": "podcast" }` |
| Narron stops the story to teach the listener | `{ "from": 45, "part": "lesson" }` |
| The guest talks to someone who is not Narron | `{ "from": 86, "part": "podcast", "talk": ["Andrés", "Lucía"] }`, with `"phone": true` on a call |
| The lines everyone says together, and the invitation to say one of your own | `{ "from": 135, "part": "practice" }` |

1. Go through the script from line 1 to the end. At each line ask: who is speaking, and to whom? When the answer changes, write an entry. When it changes back, write another.
2. A `talk` entry holds only lines of its first name. When the other person in the room answers, that line starts a new entry.
3. A name in `talk` is one the listener already knows. Before the name is said, use the word the script uses: `Mom`, `the driver`.

`clock`, one entry each time the story moves to another time:

1. `show` is what the clock says: `Fri 6:30 PM`, or words when the script gives no hour, such as `Last June`. At most 16 characters.
2. `said` is copied from the script: the words that tell the listener this time. No words in the script, no entry. Never work out a time the script does not give.
3. A memory told for three lines or more shows its own time, `Last June`; the line that comes back to the bench sets the clock back.
4. The clock is the time in the story. It is not the time left in the video.

The renderer refuses a list that does not fit the script and says which line. An episode made before this has neither list and is rendered without a strip.

## The cut

The two-shot is the episode. A cut replaces it while a line turns the viewer toward a person who is not Narron or the guest, and while one of those two has gone to that person. A mention stays in the words and the two-shot stays: someone in the water, someone walking over, a thing left on the table.

The cut is the same board and the same people. A desk or a counter is `counter`: the person who belongs there on the right, and Narron or the guest who went there on the left. A table corner is `table`. The renderer draws both.

The cut holds through the lines that are still about seeing that person, and from the line that places Narron or the guest at that spot through the line before the one that places them back. That next line is the two-shot again.

Each cut is an entry in `lesson.json` `cuts`. `start` and `end` are the 1-based line numbers of the first and last spoken lines of the cut in the episode txt. `mark` is `counter` or `table`. `show` names the one or two people in the shot, the person who belongs at that spot first. An extra person is a cast entry with `"cutaway": true`, stays out of the two-shot, and has a `look` and a `color` like the guest.

During a cut the subtitle is still the speaker's line. A mouth opens only for a speaker who is in that shot. The vertical frame shows the cut, then returns to the named speaker.

## Sync

Subtitle text is the script line with the bracket tag removed. It is never the recognizer's wording.

Make a 16 kHz mono wav of the episode mp3 and run `{project-root}/working-space/tools/align/align_cues.py` with the lesson folder and that wav. The script writes `cues.json`. `faster-whisper` is not part of the lesson. When it is missing, install it under `{project-root}/working-space/tools/align/.tools`, which is gitignored. The lesson's word times use the same install, so leave it in place.

Before rendering, run `scripts/check_cues.py` on `cues.json`. If it exits 1, do not render. A teaching line that repeats the sentences of the line before it collapses onto that line and lasts a fraction of a second. Re-time only the flagged lines from the audio, put the script sentence back, and run the check again.

## Render

```
python3 {project-root}/working-space/tools/render/podcast/render_video.py {project-root}/working-space/episodes/scenario/{ID}/video/{ID} both
```

One run writes both files. When the plan says only one mp4 is missing, use `landscape` (`{ID}.mp4`) or `portrait` (`{ID}.vertical.mp4`) instead of `both`, so the finished one is not written over. Same audio, same cues, 30 fps, H.264, AAC. Leave those formats.

- `{ID}.mp4` is 1920×1080. The two-shot keeps Narron on the left and the guest on the right. A cut shows that cut's `show` list. YouTube.
- `{ID}.vertical.mp4` is 1080×1920. The two-shot cuts to the person named on the cue and holds them until the next cue starts. A cut shows the same people as the horizontal cut, then the next two-shot cue returns to the named speaker. Subtitle text, speaker name, and timing match the horizontal file. The burned subtitle ends above the channel name and the description, because those cover the bottom of the phone, and the bar grows upward from there. It covers part of the table, never a face. The horizontal subtitle stays at the bottom of its frame. TikTok, Reels, and Shorts.

Each file's duration matches the mp3. Sample the opening, one guest line, one teaching line, one line said to a third person, the goodbye, and one cut when the episode has one. The strip names the right part and people on each, its clock is the time the script gives, and it covers no face. The subtitle is that script line. In a two-shot the named speaker's mouth is open, and a vertical two-shot holds only that speaker above the channel name and the description. In a cut the people match `show`, and a mouth is open only when the named speaker is among them.

When the user asks for a short review before the full files, render the same 10 to 20 second window of both with `both --from <s> --to <s> --out <temp folder>`. The window contains both speakers and ends on a line boundary. The default is both full episodes.

Tell Narron the path of both mp4 files under `publish/media/{ID}/podcast/`.
