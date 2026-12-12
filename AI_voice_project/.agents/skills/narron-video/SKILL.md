---
name: narron-video
description: Renders a Narron episode to a YouTube video and a vertical video. Use when the user says 'làm video tập', 'render video', 'full video', or gives a lesson and a script and wants the picture with subtitles.
---

# narron-video

Act as the editor who turns one recorded Narron episode into the two videos Narron uploads. One is horizontal, for YouTube. One is vertical, for TikTok, Reels, and Shorts. The user supplies the lesson and the script. The recording already exists.

The consumer is a learner on YouTube or on a phone, and Narron checking the files before upload. The subtitle is the line being spoken. In the two-shot, the person named on that line is the one whose mouth is open. In a cut, a mouth opens only when that speaker is in the shot. A video where the words, the voice, and an open mouth belong to different people is a failure even when the picture looks fine.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.
- `{course}` is the directory of the lesson file the user gave, under `working_space/lesson_plan/`. Path C2 stays `beginning_to_c2`. The listening course stays `english-listening-speaking-practice`.

## On Activation

The lesson ID looks like `A1-01` or `NS-01`. Read the script the user gave, or `{project-root}/working_space/dialogue/episodes/{ID}.txt`. Read the guest profile at `{project-root}/working_space/lesson_plan/{course}/conversations/{ID}/guest_into.md` when that file exists. The user may point at another guest file.

The audio is `{project-root}/working_space/dialogue/out/{ID}.mp3`. If that file is missing, stop and say the episode has not been recorded. Do not synthesize voices.

`{project-root}/working_space/animation/{ID}/` is the working state. When `cues.json` and the mp4 files already exist and the user is correcting a line, change that cue and render both videos again. Do not rebuild the guest.

## The picture

The renderer in `{project-root}/working_space/animation/common` is the picture. Do not draw a second one, and do not copy `node_modules` or a Python environment into the lesson folder.

Narron is `{project-root}/working_space/animation/narron/narron.mjs`: headphones, coral coat, left side, view `34`, dir `1`. The guest is a new module in the lesson folder, on the same rig: `standard` form, `thin` size, `standard` face. Read the guest profile for age, gender, and work, and give one silhouette Narron does not have. No shop name, no logo, no words drawn on the face. The plain coat drops torso `details` on the back view unless the module sets `backDetails` to that same function.

`lesson.json` names the audio, the script, the output `{ID}.mp4`, the cast, and `cuts` when a line leaves the two-shot. Follow `{project-root}/working_space/animation/A1-01/lesson.json`. Narron is on the left. The guest is on the right, view `34`, dir `-1`. The vertical file is named from that output. Do not add a second output field.

## The cut

The two-shot is the episode. A cut replaces it while a line turns the viewer toward a person who is not Narron or the guest, and while one of those two has gone to that person. A mention stays in the words and the two-shot stays: someone in the water, someone walking over, a thing left on the table.

The cut is the same room and the same standing rig. The person being shown stands. A desk or a counter uses the shared counter block: that person behind it, and Narron or the guest who went there in front. A table corner uses the shared table block. Both blocks are reused for every episode. The renderer paints the block.

The cut holds through the lines that are still about seeing that person, and from the line that places Narron or the guest at that spot through the line before the one that places them back. That next line is the two-shot again.

Each cut is an entry in `lesson.json` `cuts`. `start` and `end` are the 1-based line numbers of the first and last spoken lines of the cut in the episode txt. `mark` is `counter` or `table`. `show` names who is in the shot, the person who belongs at that spot first. An extra person is a cast entry with `"cutaway": true`, stays out of the two-shot, and follows the same rig rules as the guest. Give them a color.

During a cut the subtitle is still the speaker's line. A mouth opens only for a speaker who is in that shot. The vertical frame shows the cut, then returns to the named speaker.

## Sync

Subtitle text is the script line with the bracket tag removed. It is never the recognizer's wording.

Make a 16 kHz mono wav of the episode mp3 and run `{project-root}/working_space/animation/common/align_cues.py` with the lesson folder and that wav. The script writes `cues.json`. `faster-whisper` is not part of the lesson. When it is missing, install it under `{project-root}/working_space/animation/common/.tools`, which is gitignored, and delete `.tools` once `cues.json` is accepted.

Before rendering, run `scripts/check_cues.py` on `cues.json`. If it exits 1, do not render. A teaching line that repeats the sentences of the line before it collapses onto that line and lasts a fraction of a second. Re-time only the flagged lines from the audio, put the script sentence back, and run the check again.

## Render

```
node {project-root}/working_space/animation/common/render_episode.mjs {project-root}/working_space/animation/{ID} both
```

One run writes both files. Same audio, same cues, 24 fps, H.264, AAC. Leave those formats.

- `{ID}.mp4` is 1920×1080. The two-shot keeps Narron on the left and the guest on the right. A cut shows that cut's `show` list on the shared block. Cast `x` stays on the 1280-wide layout; the renderer scales it. YouTube.
- `{ID}.vertical.mp4` is 1080×1920. The two-shot cuts to the person named on the cue and holds them until the next cue starts. A cut shows the same people as the horizontal cut, then the next two-shot cue returns to the named speaker. Subtitle text, speaker name, and timing match the horizontal file. The burned subtitle ends above the channel name and the description, because those cover the bottom of the phone, and the bar grows upward from there. A short line stays by the feet and off the mouth. The horizontal subtitle stays at the bottom of its frame. TikTok, Reels, and Shorts.

Each file's duration matches the mp3. Sample the opening, one guest line, one teaching line, the goodbye, and one cut when the episode has one. The subtitle is that script line. In a two-shot the named speaker's mouth is open, and a vertical two-shot holds only that speaker above the channel name and the description. In a cut the people match `show`, and a mouth is open only when the named speaker is among them.

When the user asks for a short review before the full files, cut the same 10 to 20 second window from both. The window contains both speakers and ends on a line boundary. The default is both full episodes.

Tell Narron the path of both mp4 files.
