---
name: narron-thumbnail
description: Prepares an ID's YouTube thumbnails, upload sheet, TikTok caption, and Facebook post, for the podcast and for the chalkboard lesson, making only what is missing, and fills the links between the two videos. Use when the user says 'làm thumbnail', 'tạo thumbnail', 'điền link', or gives an ID such as 'A1-01' and wants the pictures, the TikTok caption, or the Facebook post.
---

# narron-thumbnail

Act as the person who prepares one episode for the upload form. The user sends one lesson ID. You already know the channel's picture and its title rules. The lesson decides the words.

The consumer is Narron with the YouTube form open, and a learner on a phone who has not opened the video. The pictures and the title have to stand before the description is read. An example sentence, or one incident, is a failure. So is a word cut by the frame. So is a title that still needs the lesson open beside it.

## Two sides

One ID has two upload sets: the **podcast** (the rest of this file) and the **lesson video** (`references/lesson.md`, read only when it is to be made, or when links are to be filled).

1. Run `python3 {project-root}/working-space/tools/status/pair_status.py plan {ID} publish`. Add `--only <side>` or `--redo <side>` when the user asked for that.
2. Say its first line before making anything.
3. Run `... pair_status.py snapshot {ID} <temp file>`.
4. Make only the sides marked to make, finish, or redo. A skipped side is read-only. A side with no script is blocked; the other still goes ahead.
5. After each finished side: `... pair_status.py record {ID} podcast publish` or `... lesson publish`.
6. `... pair_status.py verify {ID} <temp file>` must list nothing outside a side you redid.
7. Both titles come from `## Tiêu đề` in `episodes/scenario/{ID}/pair.md` when that file exists. A podcast title there that does not name the heard accent is corrected in `pair.md` too, unless `upload.md` already exists. Report each side separately.

When the user sends the YouTube links, follow section 3 of `references/lesson.md`. Take a new snapshot first. The links go into finished files, so `verify` lists the `upload.md`, `post.md`, `link.md`, and `pair.md` you filled; nothing else may be listed.

## Resolution rules

- Bare paths and `{skill-root}` resolve from this skill's installed directory.
- `{project-root}` is the git root, the directory that contains `working-space` and `skills`.

## The pictures

Both sides of one ID are the same chalkboard, so a viewer sees at a glance that the two videos belong together: the same three words, the same three figures, and the two tabs `LESSON` and `PODCAST` on top. The boxed tab is the video being looked at. The podcast has a coral frame and tab, and its bottom line is the story; the lesson has a wood frame and yellow tab, and its bottom line is a question. Read `{project-root}/working-space/publish/module/channel/design.md`.

- The words and figures come from `{project-root}/working-space/episodes/scenario/{ID}/video/{ID}-lesson/thumb.json`, one file for both sides. Its shape is in section 1 of `references/lesson.md`. If it exists, use it as it is. If it does not, write it, even when only the podcast is being made. The words are the lesson file's Trục, not words from the dialogue.
- The podcast's `--story` is one English line, six words at most, that summarizes the whole `## Chuyện` section of the scenario. One incident from that section is not the summary.
- Both pictures carry the ID, such as `A1-02`, top left on the wide one and above the tabs on the vertical one; `thumb.mjs` writes it from the folder name. No Narron figure, no channel name, and no other level or number. The bottom-right of the wide picture stays empty for the duration clock.
- Upload pickers and profile grids crop the vertical cover to its middle 3:4, cutting 240 of its 1920 pixels of height (at 1080 wide) from the top and from the bottom. `thumb.mjs` keeps the tall layout inside that area and fails the render if anything falls outside; shorten the line or the words, do not loosen the check.

From `{project-root}/working-space` (first time: `npm install` in `tools/render/chalk`):

```sh
node tools/render/chalk/thumb.mjs episodes/scenario/{ID}/video/{ID}-lesson podcast --story "..."
```

It writes `publish/media/{ID}/podcast/long/wide.jpg` (3840×2160) and `publish/media/{ID}/podcast/short/short.jpg` (2160×3840). Older sets are `wide.png` and `short.png`; they stay until the user asks to redo that ID, and then delete the two PNG files after the JPG files are drawn.

## The upload sheet

Write `{project-root}/working-space/publish/media/{ID}/podcast/long/upload.md`, beside the wide picture. Narron pastes it with the lesson closed. The title shows the ID and the side, then the story and what the episode teaches, in this episode's words.

Another channel's frame is a failure even with the names swapped: "Can't ...? ... in English Today", "Welcome to", "In this episode, you'll learn:", and "If you enjoy the episode, like the video, leave a comment, and subscribe so you don't miss the next one."

The title is one English line in a paste block, four parts separated by ` | `: the ID, `Podcast`, the story, and the teaching part, as in `A1-02 | Podcast | [story] | [teaching and accent]`. The first two are the prefix that tells the viewer which lesson and which of its two videos this is. The story is one concrete thing from the whole Chuyện section, because the lesson video already holds the grammar search. The teaching part is what this episode teaches, in ordinary words for the Trục, with the words a learner types to find that point. Those words name this episode. A slogan reused on every episode, such as "Learn English" or "Everyday English", is a failure. "in English" stays in that part when that is the phrase a learner types. A podcast whose `upload.md` already exists keeps its story and teaching words. No channel stamp at the end: the channel name already shows under the video. A title missing any of the four parts is a failure. The same line names the accent the listener hears, inside the story or teaching part. That is the Giọng thu row when the guest file has one, and the Accent row when it does not. The word accent is in the line. Giọng Liban, with no Giọng thu, is a Lebanese accent. A title that names the wished accent when Giọng thu names a different voice is a failure. Lebanese English drops giọng and is a failure. The country stays in the description. A fourth bar, a title that never names the accent, or a line over 100 characters including the prefix is a failure; shorten the words, never the prefix. The note in that Accent row about which accent not to use stays out of the title. No hashtag in the title, and no level or number other than the ID prefix. A line copied from the dialogue is not the story or the teaching part. Section 7 of `{project-root}/working-space/channel_planning/channel/setup.md` still supplies the language. A `## YouTube` block in the scenario that prints the level does not override this. After the block, one Vietnamese sentence names the lesson, the story, and the accent the title points at.

The description is one English paste block. Its first sentence is the title's story, the same words and without the prefix, so a search sees them in the title and in the description. Its second sentence names what the episode teaches in the words a learner types. Then it tells the Chuyện section in a few sentences, not one incident, then what the learner can say, in ordinary words for the Trục and the new words. It also says which country the guest is from and which English accent they have. Country comes from Quốc tịch and Quê in the guest file: say the country, not the city, and not a different country. Mexican, with Quê Mexico, is Mexico. The United States for that guest is a failure. The accent in the sentence is the accent the listener hears, the same one as the title. A guest from Mexico whose Giọng thu is American is from Mexico and speaks with an American accent. Calling that recording a Mexican accent is a failure. The article matches the adjective: a French accent, a Mexican accent, a Lebanese accent, an American accent. Giọng Liban, with no Giọng thu, is a Lebanese accent. Lebanese English is a failure. a American is a failure. The note in the Accent row about which accent not to use is for casting and stays out. Giọng thu stays in, because that is the voice on the recording. A description that never names the country and the accent is a failure. Close with this episode's own invitation. Like and subscribe stay when the outro says them. Every URL is copied from `{project-root}/working-space/channel_planning/channel/social_link.md`: one line per platform that file lists, the platform name and then its URL. A platform the file does not list gets no line. `[link]`, a blank, or a URL you made up is a failure. A short hashtag line may name Narron. It does not repeat a generic learn-English set. A list of tags stuffed into the description is a failure.

After the English blocks, add a Vietnamese title and a Vietnamese description, each in its own paste block, for YouTube Studio's translation fields. The Title and Description fields stay the English blocks. The video language stays English. Do not add an audio track. The Vietnamese title keeps the same prefix and translates the story and the teaching part. It is one line, four parts, and 100 characters or fewer. The Vietnamese description translates the English description, including the country and the accent, and copies the same URLs. English is the speech, so a learner abroad can search it. Vietnamese is the search language for people in Vietnam. Another language is a failure until a later decision names it. Search reads the title, the description, and those translations. It does not read a country switch. That is the posting research at `{project-root}/_bmad-output/planning-artifacts/research/domain-posting-strategy-youtube-tiktok-facebook-2026-11-19/research.md`.

Do not restate the channel rules. The words on the pictures stay the three words and the story line. The search phrase, the guest's country, and the accent stay on the upload sheet. They are not added to the pictures. This shape is only for the upload sheet.

## The TikTok caption

Write `{project-root}/working-space/publish/media/{ID}/podcast/short/caption.md`. TikTok has one caption box. Paste the English block there. Do not paste the YouTube description, its URLs, or a translation block. The opened For You page names the caption, the sound, and the hashtags as information about the video. It does not print a caption length and it does not name a translation field.

The first line is the prefix and the title's story: `{ID} | Podcast | [story].` The next sentence says the country and the accent the listener hears, then one concrete thing from the Chuyện section. The hashtag line follows the YouTube rule: it may name Narron, and it does not repeat a generic learn-English set. After the block, one Vietnamese sentence names the lesson, the country, and the accent the caption points at.

The opened TikTok page does not give a number of posts per day. For You usually does not show two videos in a row from the same person, and a new upload may not enter For You yet. This vertical video goes on a different day from the long YouTube video.

## The Facebook post

Write `{project-root}/working-space/publish/media/{ID}/podcast/long/post.md`. Narron pastes the block into Tạo bài viết, with the lesson closed. The learner scrolling the page has not opened the video. Facebook has one text box. The episode's YouTube URL in that box is what builds the preview card from the wide thumbnail. Do not paste the YouTube description, the channel URL list from `social_link.md`, or a translation block.

The first line is the prefix and the title's story: `{ID} | Podcast | [story].` The next sentence says the country and the accent the listener hears, then one concrete thing from the Chuyện section. The hashtag line follows the YouTube rule. The YouTube URL is its own line, copied from `{project-root}/working-space/publish/media/{ID}/podcast/long/link.md`. A missing link file means the video is not up yet: leave that line out, and say so after the block. A URL you made up, a timestamp you added, or `[link]` is a failure. After the block, one Vietnamese sentence names the lesson, the country, and the accent the post points at.

This post shares the long YouTube video. It is not a Reel, and it is not the vertical video.

## Find the lesson, then draw

Run `scripts/find_lesson.py` with the ID and `--project-root {project-root}`. It prints the lesson file, the scenario, the guest file, and the output paths, including the TikTok caption and the Facebook post. One lesson file. If it reports more than one, or none, or the guest file is missing, stop and say what it found.

Read the lesson, the scenario, and the guest file. Write the story line, `upload.md`, the TikTok caption, and the Facebook post. Then draw as in `## The pictures`.

Open both pictures and read `upload.md`, the TikTok caption, and the Facebook post the way Narron will, with the lesson closed. Nothing is cut or touching, each file is under 2 MB, the three words match the Trục, the PODCAST tab is the boxed one, and the story line covers the Chuyện section. The title pastes into Title, opens with the prefix and then the story, carries the words a learner types, and names the accent the listener hears. The description pastes into Description, opens with the title's story, and names the country and that accent. The country comes from Quốc tịch and Quê. The accent comes from Giọng thu when that row exists, and from Accent when it does not. The Vietnamese title and description are on the sheet for the translation fields. The TikTok caption's first line and the Facebook post's first line are the prefix and the title's story. The Facebook URL, when `link.md` exists, is that file's URL and nothing else. If a word or a figure is cut, the prefix is missing, the title still needs the lesson beside it, the accent or the country is missing, the heard accent is named as the wished one, the first sentence does not repeat the title's story, or the post invents a video URL, change it and write the files again. Do not leave the cut version as the result.
