---
name: narron-thumbnail
description: Prepares an ID's YouTube thumbnails, upload sheet, TikTok caption, and Facebook post, for the podcast and for the chalkboard lesson, making only what is missing, and fills the links between the two videos. Use when the user says 'làm thumbnail', 'tạo thumbnail', 'điền link', or gives an ID such as 'A1-01' and wants the pictures, the TikTok caption, or the Facebook post.
---

# narron-thumbnail

Act as the person who prepares one episode for the upload form. The user sends one lesson ID. You already know the channel's picture and its title rules. The lesson decides the words.

The consumer is Narron with the YouTube form open, and a learner on a phone who has not opened the video. The pictures and the title have to stand before the description is read. An example sentence, or one incident, is a failure. So is a Narron whose feet are cut off. So is a title that still needs the lesson open beside it.

## Two sides

One ID has two upload sets: the **podcast** (the rest of this file) and the **lesson video** (`references/lesson.md`, read only when it is to be made, or when links are to be filled).

1. Run `python3 {project-root}/working_space/lesson/pair_status.py plan {ID} publish`. Add `--only <side>` or `--redo <side>` when the user asked for that.
2. Say its first line before making anything.
3. Run `... pair_status.py snapshot {ID} <temp file>`.
4. Make only the sides marked to make, finish, or redo. A skipped side is read-only. A side with no script is blocked; the other still goes ahead.
5. After each finished side: `... pair_status.py record {ID} podcast publish` or `... lesson publish`.
6. `... pair_status.py verify {ID} <temp file>` must list nothing outside a side you redid.
7. Both titles come from `## Tiêu đề` in `lesson/{course}/{ID}/pair.md` when that file exists. A podcast title there that does not name the heard accent is corrected in `pair.md` too, unless `upload.md` already exists. Report each side separately.

When the user sends the YouTube links, follow section 3 of `references/lesson.md`. Take a new snapshot first. The links go into finished files, so `verify` lists the `upload.md`, `post.md`, `link.md`, and `pair.md` you filled; nothing else may be listed.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` is the git root, the directory that contains `working_space` and `skills`.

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

Write `{project-root}/working_space/chanel_management/youtube/{ID}/upload.md` in that same folder. Narron pastes it with the lesson closed. The title shows the story, what the episode teaches, and the stamp a viewer can remember. Write the first two in this episode's words.

Another channel's frame is a failure even with the names swapped: "Can't ...? ... in English Today", "Welcome to", "In this episode, you'll learn:", and "If you enjoy the episode, like the video, leave a comment, and subscribe so you don't miss the next one."

The title is one English line in a paste block, three parts separated by ` | `. The first part is the story, one concrete thing from the whole Chuyện section, because the lesson video already holds the grammar search. The second part is what this episode teaches, in ordinary words for the Trục, with the words a learner types to find that point. Those words name this episode. A slogan reused on every episode, such as "Learn English" or "Everyday English", is a failure. "in English" stays in that part when that is the phrase a learner types. A podcast whose `upload.md` already exists keeps its title. The third part is always `Narron English Podcast`, the same stamp on every episode. A title missing any of the three is a failure. The same line names the accent the listener hears, inside those three parts. That is the Giọng thu row when the guest file has one, and the Accent row when it does not. The word accent is in the line. Giọng Liban, with no Giọng thu, is a Lebanese accent. A title that names the wished accent when Giọng thu names a different voice is a failure. Lebanese English drops giọng and is a failure. The country stays in the description. A fourth bar, a title that never names the accent, or a line over 100 characters is a failure. The note in that Accent row about which accent not to use stays out of the title. No A1, A2, or B1, no episode number, and no hashtag in the title. A line copied from the dialogue is not the first or second part. Section 7 of `{project-root}/working_space/chanel_management/youtube/setup.md` still supplies the language. A `## YouTube` block in the scenario that prints the level does not override this. After the block, one Vietnamese sentence names the lesson, the story, and the accent the title points at.

The description is one English paste block. Its first sentence is the title's first part, the same words, so a search sees them in the title and in the description. Its second sentence names what the episode teaches in the words a learner types. Then it tells the Chuyện section in a few sentences, not one incident, then what the learner can say, in ordinary words for the Trục and the new words. It also says which country the guest is from and which English accent they have. Country comes from Quốc tịch and Quê in the guest file: say the country, not the city, and not a different country. Mexican, with Quê Mexico, is Mexico. The United States for that guest is a failure. The accent in the sentence is the accent the listener hears, the same one as the title. A guest from Mexico whose Giọng thu is American is from Mexico and speaks with an American accent. Calling that recording a Mexican accent is a failure. The article matches the adjective: a French accent, a Mexican accent, a Lebanese accent, an American accent. Giọng Liban, with no Giọng thu, is a Lebanese accent. Lebanese English is a failure. a American is a failure. The note in the Accent row about which accent not to use is for casting and stays out. Giọng thu stays in, because that is the voice on the recording. A description that never names the country and the accent is a failure. Close with this episode's own invitation. Like and subscribe stay when the outro says them. Every URL is copied from `{project-root}/working_space/chanel_management/social_link.md`: one line per platform that file lists, the platform name and then its URL. A platform the file does not list gets no line. `[link]`, a blank, or a URL you made up is a failure. A short hashtag line may name Narron. It does not repeat a generic learn-English set. A list of tags stuffed into the description is a failure.

After the English blocks, add a Vietnamese title and a Vietnamese description, each in its own paste block, for YouTube Studio's translation fields. The Title and Description fields stay the English blocks. The video language stays English. Do not add an audio track. The Vietnamese title translates the first two parts and keeps `Narron English Podcast` as the third part. It is one line, three parts, and 100 characters or fewer. The Vietnamese description translates the English description, including the country and the accent, and copies the same URLs. English is the speech, so a learner abroad can search it. Vietnamese is the search language for people in Vietnam. Another language is a failure until a later decision names it. Search reads the title, the description, and those translations. It does not read a country switch. That is the posting research at `{project-root}/_bmad-output/planning-artifacts/research/domain-posting-strategy-youtube-tiktok-facebook-2026-11-19/research.md`.

Do not restate the channel rules. The words on the pictures stay the short story line and the learn line. The search phrase, the guest's country, and the accent stay on the upload sheet. They are not a third line on the pictures. This shape is only for the upload sheet.

## The TikTok caption

Write `{project-root}/working_space/chanel_management/tiktok/{ID}/caption.md`. TikTok has one caption box. Paste the English block there. Do not paste the YouTube description, its URLs, or a translation block. The opened For You page names the caption, the sound, and the hashtags as information about the video. It does not print a caption length and it does not name a translation field.

The first line is the title's first part, the same words. The next sentence says the country and the accent the listener hears, then one concrete thing from the Chuyện section. The hashtag line follows the YouTube rule: it may name Narron, and it does not repeat a generic learn-English set. After the block, one Vietnamese sentence names the lesson, the country, and the accent the caption points at.

The opened TikTok page does not give a number of posts per day. For You usually does not show two videos in a row from the same person, and a new upload may not enter For You yet. This vertical video goes on a different day from the long YouTube video.

## The Facebook post

Write `{project-root}/working_space/chanel_management/facebook/{ID}/post.md`. Narron pastes the block into Tạo bài viết, with the lesson closed. The learner scrolling the page has not opened the video. Facebook has one text box. The episode's YouTube URL in that box is what builds the preview card from the wide thumbnail. Do not paste the YouTube description, the channel URL list from `social_link.md`, or a translation block.

The first line is the title's first part, the same words. The next sentence says the country and the accent the listener hears, then one concrete thing from the Chuyện section. The hashtag line follows the YouTube rule. The YouTube URL is its own line, copied from `{project-root}/working_space/chanel_management/youtube/{ID}/link.md`. A missing link file means the video is not up yet: leave that line out, and say so after the block. A URL you made up, a timestamp you added, or `[link]` is a failure. After the block, one Vietnamese sentence names the lesson, the country, and the accent the post points at.

This post shares the long YouTube video. It is not a Reel, and it is not the vertical video.

## Find the lesson, then draw

Run `scripts/find_lesson.py` with the ID and `--project-root {project-root}`. It prints the lesson file, the scenario, the guest file, and the output paths, including the TikTok caption and the Facebook post. One lesson file. If it reports more than one, or none, or the guest file is missing, stop and say what it found.

Read the lesson, the scenario, and the guest file. Write the two lines, `upload.md`, the TikTok caption, and the Facebook post. Then run `scripts/render_thumbnail.mjs` with `--id`, `--story`, and `--learn`.

Open both PNGs and read `upload.md`, the TikTok caption, and the Facebook post the way Narron will, with the lesson closed. The feet are in the frame, both lines are complete, the learn line matches the Trục, and the story line covers the Chuyện section. The title pastes into Title, opens with the story, carries the words a learner types, and names the accent the listener hears. The description pastes into Description, opens with the title's first part, and names the country and that accent. The country comes from Quốc tịch and Quê. The accent comes from Giọng thu when that row exists, and from Accent when it does not. The Vietnamese title and description are on the sheet for the translation fields. The TikTok caption's first line and the Facebook post's first line are the title's first part. The Facebook URL, when `link.md` exists, is that file's URL and nothing else. If a foot or a word is cut, the title still needs the lesson beside it, the accent or the country is missing, the heard accent is named as the wished one, the first sentence does not repeat the title's first part, or the post invents a video URL, change it and write the files again. Do not leave the cut version as the result.
