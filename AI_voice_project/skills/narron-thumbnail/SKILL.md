---
name: narron-thumbnail
description: Prepares a lesson's YouTube thumbnails and upload sheet. Use when the user says 'làm thumbnail', 'tạo thumbnail', or gives a lesson ID such as 'A1-01' and wants the pictures.
---

# narron-thumbnail

Act as the person who prepares one episode for the upload form. The user sends one lesson ID. You already know the channel's picture and its title rules. The lesson decides the words.

The consumer is Narron with the YouTube form open, and a learner on a phone who has not opened the video. The pictures and the title have to stand before the description is read. An example sentence, or one incident, is a failure. So is a Narron whose feet are cut off. So is a title that still needs the lesson open beside it.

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

Write both files in the lesson's own folder. Channel art and `design.md` stay in `images/`.

- `{project-root}/working_space/chanel_management/youtube/{ID}/wide.png` at 3840×2160
- `{project-root}/working_space/chanel_management/youtube/{ID}/short.png` at 2160×3840

## The upload sheet

Write `{project-root}/working_space/chanel_management/youtube/{ID}/upload.md` in that same folder. Narron pastes it with the lesson closed. The title shows what the episode teaches, the story inside it, and the stamp a viewer can remember. Write the first two in this episode's words.

Another channel's frame is a failure even with the names swapped: "Can't ...? ... in English Today", "Welcome to", "In this episode, you'll learn:", and "If you enjoy the episode, like the video, leave a comment, and subscribe so you don't miss the next one."

The title is one English line in a paste block, three parts separated by ` | `. The first part is what this episode teaches, in ordinary words for the Trục, and it opens with the words a learner types to find that point. Those words name this episode. A slogan reused on every episode, such as "Learn English" or "Everyday English", is a failure. "in English" stays in the first part when that is the phrase a learner types. The second part is the story, one concrete thing from the whole Chuyện section. The third part is always `Narron English Podcast`, the same stamp on every episode. A title missing any of the three is a failure. The same line names the guest's English accent, in ordinary English, from the Accent row of the guest file, inside those three parts. The word accent is in the line. Giọng Liban is a Lebanese accent. Lebanese English drops giọng and is a failure. The country stays in the description. A fourth bar, a title that never names the accent, or a line over 100 characters is a failure. The note in that Accent row about which accent not to use stays out of the title. No A1, A2, or B1, no episode number, and no hashtag in the title. A line copied from the dialogue is not the first or second part. Section 7 of `{project-root}/working_space/chanel_management/youtube/setup.md` still supplies the language. A `## YouTube` block in the scenario that prints the level does not override this. After the block, one Vietnamese sentence names the lesson, the story, and the accent the title points at.

The description is one English paste block. Its first sentence is the title's first part, the same words, so a search sees them in the title and in the description. Then it tells the Chuyện section in a few sentences, not one incident, then what the learner can say, in ordinary words for the Trục and the new words. It also says which country the guest is from and which English accent they have. Country comes from Quốc tịch and Quê in the guest file: say the country, not the city, and not a different country. Mexican, with Quê Mexico, is Mexico. America for that guest is a failure. Accent comes from the Accent row, in ordinary English, and the word accent is in the sentence. The article matches the adjective: a French accent, a Mexican accent, a Lebanese accent, an American accent. Giọng Liban is a Lebanese accent. Lebanese English is a failure. a American is a failure. The note in that row about which accent not to use is for casting and stays out. A description that never names the country and the accent is a failure. Close with this episode's own invitation. Like and subscribe stay when the outro says them. Every URL is copied from `{project-root}/working_space/chanel_management/social_link.md`: one line per platform that file lists, the platform name and then its URL. A platform the file does not list gets no line. `[link]`, a blank, or a URL you made up is a failure. A short hashtag line may name Narron. It does not repeat a generic learn-English set. A list of tags stuffed into the description is a failure.

After the English blocks, add a Vietnamese title and a Vietnamese description, each in its own paste block, for YouTube Studio's translation fields. The Title and Description fields stay the English blocks. The video language stays English. Do not add an audio track. The Vietnamese title translates the first two parts and keeps `Narron English Podcast` as the third part. It is one line, three parts, and 100 characters or fewer. The Vietnamese description translates the English description, including the country and the accent, and copies the same URLs. English is the speech, so a learner abroad can search it. Vietnamese is the search language for people in Vietnam. Another language is a failure until a later decision names it. Search reads the title, the description, and those translations. It does not read a country switch. That is the posting research at `{project-root}/_bmad-output/planning-artifacts/research/domain-posting-strategy-youtube-tiktok-facebook-2026-11-19/research.md`.

Do not restate the channel rules. The words on the pictures stay the short story line and the learn line. The search phrase, the guest's country, and the accent stay on the upload sheet. They are not a third line on the pictures. This shape is only for the upload sheet.

## Find the lesson, then draw

Run `scripts/find_lesson.py` with the ID and `--project-root {project-root}`. It prints the lesson file, the scenario, the guest file, and the three output paths. One lesson file. If it reports more than one, or none, or the guest file is missing, stop and say what it found.

Read the lesson, the scenario, and the guest file. Write the two lines and `upload.md`. Then run `scripts/render_thumbnail.mjs` with `--id`, `--story`, and `--learn`.

Open both PNGs and read `upload.md` the way Narron will, with the lesson closed. The feet are in the frame, both lines are complete, the learn line matches the Trục, and the story line covers the Chuyện section. The title pastes into Title, opens with the words a learner types, and names the accent. The description pastes into Description, opens with those same words, and names the country and the accent. Both come from the guest file. The Vietnamese title and description are on the sheet for the translation fields. If a foot or a word is cut, the title still needs the lesson beside it, the accent or the country is missing, or the first sentence does not repeat the title's first part, change it and write the files again. Do not leave the cut version as the result.
