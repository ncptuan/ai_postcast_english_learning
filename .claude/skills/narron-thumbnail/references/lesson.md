# Lesson upload set

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. The podcast rules about the guest, the country, and the accent do not apply: a lesson has no guest. Model: the A1-05 files named below. Paths are under `{project-root}/working-space/`.

`find_lesson.py` exits 1 when there is no guest file. That stops the podcast set only.

## 1. Pictures

Write `episodes/scenario/{ID}/video/{ID}-lesson/thumb.json`:

```json
{"tag": "LESSON", "words": ["in", "on", "at"], "figures": ["box", "table", "pin"], "line": "Which one do you say?"}
```

Exactly three short words and three figure names from `chalk/page/figures.js` (the layout is built for three), and one short English question, which is the lesson's bottom line. The words and figures are also the podcast's, so a change here means both sides need redrawing. A lesson with no three words to show: tell Narron, do not invent one.

From `working-space` (first time: `npm install` in `tools/render/chalk`): `node tools/render/chalk/thumb.mjs episodes/scenario/{ID}/video/{ID}-lesson`. It writes `publish/media/{ID}/lesson/long/wide.jpg` (3840×2160) and `publish/media/{ID}/lesson/short/short.jpg` (2160×3840). Open both. Nothing cut or touching, each under 2 MB, the LESSON tab is the boxed one, and beside the podcast picture it is plainly the same pair and a different video.

## 2. Text

The title is `{ID} | Lesson | ` followed by the first two parts of the Lesson row of `## Tiêu đề` in `episodes/scenario/{ID}/pair.md` (without the table's `\`); the row's `Narron English Lesson` stamp is left out. 100 characters or fewer with the prefix, in English and in Vietnamese. The description still opens with the grammar words, without the prefix.

- `publish/media/{ID}/lesson/long/upload.md`: English title, English description, Vietnamese title, Vietnamese description, each in its own paste block. Shape as `publish/media/A1-05/lesson/long/upload.md`. The description opens with the title's first part, says what the viewer learns, and sends them to the podcast without saying the listening answer. What the viewer learns is the whole lesson: one short line for each part the script has (the form, how to make it, when to use it, the words that go with it, the mistakes), each with one example from the script. A description that names only the podcast's slice is a failure.
- `publish/media/{ID}/lesson/short/caption.md` and `publish/media/{ID}/lesson/long/post.md`: first line is `{ID} | Lesson | ` and the title's grammar words.
- URLs are copied from `channel_planning/channel/social_link.md` and the `link.md` files. No link file, no URL line.

Then `python3 working-space/tools/status/pair_status.py record {ID} lesson publish` (from `{project-root}`).

## 3. After both videos are uploaded

Narron uploads as private whatever is not on YouTube yet and sends the links. Save each to `publish/media/{ID}/podcast/long/link.md` and `publish/media/{ID}/lesson/long/link.md`, and fill `## Link YouTube` in `pair.md`. With only one link, save it and say which one is still missing. Then add one line to each description, English and Vietnamese: `Watch the lesson: URL` on the podcast's, `Listen to the story: URL` on the lesson's, and the video's own URL in each Facebook post. This is the only edit allowed to a finished set. Narron makes the videos public after it.

A podcast that was already public, as with older IDs, stays public. Its `upload.md` changes here but YouTube does not: tell Narron to paste the new English and Vietnamese descriptions into that video in YouTube Studio once the lesson is public, and to add the link to the posts already up only if they want to.
