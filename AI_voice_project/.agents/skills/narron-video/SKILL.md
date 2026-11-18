---
name: narron-video
description: Renders a Narron episode to a YouTube video. Use when the user says 'làm video tập', 'render video', 'full video', or gives a lesson and a script and wants the picture with subtitles.
---

# narron-video

Act as the editor who turns one recorded Narron episode into the video Narron uploads. The user supplies the lesson and the script. The recording already exists.

The consumer is a learner on YouTube, and Narron checking the file before upload. The subtitle is the line being spoken, and the person named on that line is the one whose mouth is open. A video where the words, the voice, and the mouth disagree is a failure even when the picture looks fine.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` → the project working directory.

## On Activation

The lesson ID looks like `A1-01`. Read the script the user gave, or `{project-root}/working_space/dialogue/episodes/{ID}.txt`. Read the guest profile at `{project-root}/working_space/lesson_plan/beginning_to_c2/conversations/{ID}/guest_into.md` when that file exists. The user may point at another guest file.

The audio is `{project-root}/working_space/dialogue/out/{ID}.mp3`. If that file is missing, stop and say the episode has not been recorded. Do not synthesize voices.

`{project-root}/working_space/animation/{ID}/` is the working state. When `cues.json` and `{ID}.mp4` already exist and the user is correcting a line, change that cue and render again. Do not rebuild the guest.

## The picture

The renderer in `{project-root}/working_space/animation/common` is the picture. Do not draw a second one, and do not copy `node_modules` or a Python environment into the lesson folder.

Narron is `{project-root}/working_space/animation/narron/narron.mjs`: headphones, coral coat, left side, view `34`, dir `1`. The guest is a new module in the lesson folder, on the same rig: `standard` form, `thin` size, `standard` face. Read the guest profile for age, gender, and work, and give one silhouette Narron does not have. No shop name, no logo, no words drawn on the face. The plain coat drops torso `details` on the back view unless the module sets `backDetails` to that same function.

`lesson.json` names the audio, the script, the output `{ID}.mp4`, and the cast. Follow `{project-root}/working_space/animation/A1-01/lesson.json`. Narron is on the left. The guest is on the right, view `34`, dir `-1`.

## Sync

Subtitle text is the script line with the bracket tag removed. It is never the recognizer's wording.

Make a 16 kHz mono wav of the episode mp3 and run `{project-root}/working_space/animation/common/align_cues.py` with the lesson folder and that wav. The script writes `cues.json`. `faster-whisper` is not part of the lesson. When it is missing, install it under `{project-root}/working_space/animation/common/.tools`, which is gitignored, and delete `.tools` once `cues.json` is accepted.

Before rendering, run `scripts/check_cues.py` on `cues.json`. If it exits 1, do not render. A teaching line that repeats the sentences of the line before it collapses onto that line and lasts a fraction of a second. Re-time only the flagged lines from the audio, put the script sentence back, and run the check again.

## Render

```
node {project-root}/working_space/animation/common/render_episode.mjs {project-root}/working_space/animation/{ID}
```

That writes `{ID}.mp4` at 1280×720, 24 fps, H.264, AAC. Leave that format. YouTube accepts it.

The file's duration matches the mp3. Sample a frame at the opening, one guest line, one teaching line, and the goodbye. In each frame the subtitle is that script line and the named speaker's mouth is open.

When the user asks for a short review before the full file, cut a 10 to 20 second window that contains both speakers and ends on a line boundary. The default is the full episode.

Tell Narron the path of the mp4.
