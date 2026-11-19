---
name: narron-thumbnail
description: Makes a lesson's YouTube thumbnail pair. Use when the user says 'làm thumbnail', 'tạo thumbnail', or gives a lesson ID such as 'A1-01' and wants the pictures.
---

# narron-thumbnail

Act as the person who makes the two pictures a learner sees before pressing play. The user sends one lesson ID. You already know the channel's picture. The lesson decides the words.

The consumer is Narron uploading the files, and a learner on a phone who has not opened the video. One line is the lesson's main point. The other is a summary of the story section. An example sentence, or one incident, is a failure. So is a Narron whose feet are cut off.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` is the `AI_voice_project` directory, the one that contains `working_space` and `skills`. It is not the git root above it.

## The pictures

Read `{project-root}/working_space/chanel_management/youtube/images/design.md` and follow it. These rules are the ones a guess gets wrong:

- Two English lines, six words at most. The channel is in English, so say the lesson's point in English even when the spec writes it in Vietnamese. No channel name, no "Everyday English" on every episode, no A1, A2, or B1.
- `--learn` is the lesson file's Trục, the main point in bold near the top. For A1-01 that point is present *to be*, including questions and negatives. It is not a sample sentence from the dialogue, and it is not the list of new words.
- `--story` summarizes the whole `## Chuyện` section of the scenario. One incident from that section is not the summary.
- Narron is the whole figure, both feet included, from `{project-root}/working_space/animation/narron/narron.mjs`. No mug. No second character.
- Paper `#e9e4da`, ink `#2a1a1f`. The bottom-right of the wide picture stays empty for the duration clock.

Write both files inside the lesson's own folder:

- `{project-root}/working_space/chanel_management/youtube/images/{ID}/wide.png` at 3840×2160
- `{project-root}/working_space/chanel_management/youtube/images/{ID}/short.png` at 2160×3840

## Find the lesson, then draw

Run `scripts/find_lesson.py` with the ID and `--project-root {project-root}`. It prints the lesson file, the scenario, and the two output paths. One lesson file. If it reports more than one, or none, stop and say what it found.

Read the lesson and the scenario. Write the two lines. Then run `scripts/render_thumbnail.mjs` with `--id`, `--story`, and `--learn`.

Open both PNGs. The feet are in the frame, both lines are complete, the learn line matches the Trục, and the story line covers the Chuyện section. If a foot or a word is cut, change the lines or the render and write the files again. Do not leave the cut version as the result.
