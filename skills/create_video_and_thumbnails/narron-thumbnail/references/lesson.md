# Lesson upload set

The contract is `{project-root}/_bmad-output/specs/spec-lesson-video/SPEC.md`. The podcast rules about the guest, the country, and the accent do not apply: a lesson has no guest. Model: the A1-05 files named below. Paths are under `{project-root}/working_space/`.

`find_lesson.py` exits 1 when there is no guest file. That stops the podcast set only.

## 1. Pictures

Write `animation/{ID}-lesson/thumb.json`:

```json
{"tag": "LESSON", "words": ["in", "on", "at"], "figures": ["box", "table", "pin"], "line": "Which one do you say?"}
```

Exactly three short words and three figure names from `chalk/page/figures.js` (the layout is built for three), and one short English question, which is the lesson's bottom line. The words and figures are also the podcast's, so a change here means both sides need redrawing. A lesson with no three words to show: tell Narron, do not invent one.

From `working_space` (first time: `npm install` in `animation/chalk`): `node animation/chalk/thumb.mjs animation/{ID}-lesson`. It writes `chanel_management/youtube/{ID}-lesson/wide.jpg` (3840×2160) and `short.jpg` (2160×3840). Open both. Nothing cut or touching, each under 2 MB, the LESSON tab is the boxed one, and beside the podcast picture it is plainly the same pair and a different video.

## 2. Text

The title is the Lesson row of `## Tiêu đề` in `lesson/{course}/{ID}/pair.md` (without the table's `\`). Three parts, 100 characters or fewer, no level, no episode number.

- `chanel_management/youtube/{ID}-lesson/upload.md`: English title, English description, Vietnamese title, Vietnamese description, each in its own paste block. Shape as `youtube/A1-05-lesson/upload.md`. The description opens with the title's first part, says what the viewer learns, and sends them to the podcast without saying the listening answer.
- `chanel_management/tiktok/{ID}-lesson/caption.md` and `chanel_management/facebook/{ID}-lesson/post.md`: first line is the title's first part.
- URLs are copied from `chanel_management/social_link.md` and the `link.md` files. No link file, no URL line.

Then `python3 working_space/lesson/pair_status.py record {ID} lesson publish` (from `{project-root}`).

## 3. After both videos are uploaded

Narron uploads as private whatever is not on YouTube yet and sends the links. Save each to `youtube/{ID}/link.md` and `youtube/{ID}-lesson/link.md`, and fill `## Link YouTube` in `pair.md`. With only one link, save it and say which one is still missing. Then add one line to each description, English and Vietnamese: `Watch the lesson: URL` on the podcast's, `Listen to the story: URL` on the lesson's, and the video's own URL in each Facebook post. This is the only edit allowed to a finished set. Narron makes the videos public after it.

A podcast that was already public, as with older IDs, stays public. Its `upload.md` changes here but YouTube does not: tell Narron to paste the new English and Vietnamese descriptions into that video in YouTube Studio once the lesson is public, and to add the link to the posts already up only if they want to.
