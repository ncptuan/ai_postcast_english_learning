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

`{project-root}/working-space/episodes/scenario/{ID}/video/{ID}/` is the working state: cues, `lesson.json`, the guest module, sprites. The finished videos are not kept there. They are `{project-root}/working-space/publish/media/{ID}/podcast/long/{ID}.mp4` and `{project-root}/working-space/publish/media/{ID}/podcast/short/{ID}.vertical.mp4`, and the renderer puts them there itself. When `cues.json` and the mp4 files already exist and the user is correcting a line, change that cue and render both videos again. Do not rebuild the guest.

## The picture

The renderer in `{project-root}/working-space/tools/render/podcast` is the picture. Do not draw a second one, and do not copy `node_modules` or a Python environment into the lesson folder.

Narron is `{project-root}/working-space/tools/render/narron/narron.mjs`: headphones, coral coat, left side, view `34`, dir `1`. The guest is a new module in the lesson folder, on the same rig: `standard` form, `thin` size, `standard` face. Read the guest profile for age, gender, and work, and give one silhouette Narron does not have. No shop name, no logo, no words drawn on the face. The plain coat drops torso `details` on the back view unless the module sets `backDetails` to that same function.

`lesson.json` names the audio, the script, the output `{ID}.mp4`, the cast, and `cuts` when a line leaves the two-shot. Follow `{project-root}/working-space/episodes/scenario/A1-01/video/A1-01/lesson.json`. Narron is on the left. The guest is on the right, view `34`, dir `-1`. The vertical file is named from that output. Do not add a second output field.

## The cut

The two-shot is the episode. A cut replaces it while a line turns the viewer toward a person who is not Narron or the guest, and while one of those two has gone to that person. A mention stays in the words and the two-shot stays: someone in the water, someone walking over, a thing left on the table.

The cut is the same room and the same standing rig. The person being shown stands. A desk or a counter uses the shared counter block: that person behind it, and Narron or the guest who went there in front. A table corner uses the shared table block. Both blocks are reused for every episode. The renderer paints the block.

The cut holds through the lines that are still about seeing that person, and from the line that places Narron or the guest at that spot through the line before the one that places them back. That next line is the two-shot again.

Each cut is an entry in `lesson.json` `cuts`. `start` and `end` are the 1-based line numbers of the first and last spoken lines of the cut in the episode txt. `mark` is `counter` or `table`. `show` names who is in the shot, the person who belongs at that spot first. An extra person is a cast entry with `"cutaway": true`, stays out of the two-shot, and follows the same rig rules as the guest. Give them a color.

During a cut the subtitle is still the speaker's line. A mouth opens only for a speaker who is in that shot. The vertical frame shows the cut, then returns to the named speaker.

## Sync

Subtitle text is the script line with the bracket tag removed. It is never the recognizer's wording.

Make a 16 kHz mono wav of the episode mp3 and run `{project-root}/working-space/tools/align/align_cues.py` with the lesson folder and that wav. The script writes `cues.json`. `faster-whisper` is not part of the lesson. When it is missing, install it under `{project-root}/working-space/tools/align/.tools`, which is gitignored. The lesson's word times use the same install, so leave it in place.

Before rendering, run `scripts/check_cues.py` on `cues.json`. If it exits 1, do not render. A teaching line that repeats the sentences of the line before it collapses onto that line and lasts a fraction of a second. Re-time only the flagged lines from the audio, put the script sentence back, and run the check again.

## Render

```
node {project-root}/working-space/tools/render/podcast/render_episode.mjs {project-root}/working-space/episodes/scenario/{ID}/video/{ID} both
```

One run writes both files. When the plan says only one mp4 is missing, use `landscape` (`{ID}.mp4`) or `portrait` (`{ID}.vertical.mp4`) instead of `both`, so the finished one is not written over. Same audio, same cues, 24 fps, H.264, AAC. Leave those formats.

- `{ID}.mp4` is 1920×1080. The two-shot keeps Narron on the left and the guest on the right. A cut shows that cut's `show` list on the shared block. Cast `x` stays on the 1280-wide layout; the renderer scales it. YouTube.
- `{ID}.vertical.mp4` is 1080×1920. The two-shot cuts to the person named on the cue and holds them until the next cue starts. A cut shows the same people as the horizontal cut, then the next two-shot cue returns to the named speaker. Subtitle text, speaker name, and timing match the horizontal file. The burned subtitle ends above the channel name and the description, because those cover the bottom of the phone, and the bar grows upward from there. A short line stays by the feet and off the mouth. The horizontal subtitle stays at the bottom of its frame. TikTok, Reels, and Shorts.

Each file's duration matches the mp3. Sample the opening, one guest line, one teaching line, the goodbye, and one cut when the episode has one. The subtitle is that script line. In a two-shot the named speaker's mouth is open, and a vertical two-shot holds only that speaker above the channel name and the description. In a cut the people match `show`, and a mouth is open only when the named speaker is among them.

When the user asks for a short review before the full files, cut the same 10 to 20 second window from both. The window contains both speakers and ends on a line boundary. The default is both full episodes.

Tell Narron the path of both mp4 files under `publish/media/{ID}/podcast/`.
