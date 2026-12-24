<!-- bmad:context -->
<!-- Verified 2026-11-19 against e75ecfc. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## Narron

Narron is an English-learning podcast and its videos. Product files live in this repo root: Vietnamese lesson specs, English spoken scripts, ElevenLabs audio, and the renderer in `working_space/animation/common`. Planning tables are in `working_space/courses/`. The episode contract is `_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`. In the Narron skills, `{project-root}` is this git root. Each ID has two products: the podcast, and a chalkboard lesson video whose contract is `_bmad-output/specs/spec-lesson-video/SPEC.md`.

## Where things are

- When a file in `working_space/rules/` disagrees with the spec, follow the spec.
- Path C2 specs and conversations stay in `working_space/lesson_plan/beginning_to_c2/`. The listening course stays in `working_space/lesson_plan/english-listening-speaking-practice/`. Write each episode in its own course folder.
- One episode is `lesson_plan/{course}/conversations/{ID}/scenario.md`, `guest_into.md`, and `working_space/dialogue/episodes/{ID}.txt`. The txt file is spoken turns only (`Name: [tag] words`).
- One lesson is `lesson/{course}/{ID}/pair.md` and `lesson.md`, `dialogue/episodes/{ID}-lesson.txt`, and `animation/{ID}-lesson/`. In a lesson txt, `[pause 3]` on its own line is three seconds of silence for the viewer to answer. Its upload files are in `chanel_management/{youtube,tiktok,facebook}/{ID}-lesson/`. The paths are under `working_space/`; the `-lesson` suffix keeps the podcast's files safe.
- Edit a Narron skill in `skills/<group>/<name>/`, then copy it to `.claude/skills/` and `.agents/skills/`. Loaders read the copies.

## Running and verifying

- From the repo root, render audio with `python3 working_space/dialogue/render_dialogue.py working_space/dialogue/episodes/{ID}.txt`. The script reads `ELEVENLABS_API_KEY` from `dialogue/.env` and speaker keys from `dialogue/voices.json`, both beside the script. Without `ffmpeg` on `PATH`, parts are concatenated and speech is not slowed.
- From the repo root, render both videos with `node working_space/animation/common/render_episode.mjs working_space/animation/{ID} both`. There is no npm script. Align and the cue check are in `skills/create_video_and_thumbnails/narron-video/SKILL.md`.
- `python3 working_space/lesson/pair_status.py {ID}` (or `--all`) reports what each side already has, and whether the two still match. Ask it before writing or rendering; a side that exists is read-only unless the user asks to redo it. After finishing a stage run `... pair_status.py record {ID} podcast|lesson write|audio|video|publish`. `... plan {ID} <stage>` says what to do with each side; `... snapshot {ID} <file>` before a stage and `... verify {ID} <file>` after show that existing files were not changed. Tests: `python3 -m unittest working_space/lesson/test_pair_status.py`.
- Lesson audio is free on Voicebox: `python3 working_space/dialogue/render_dialogue.py working_space/dialogue/episodes/{ID}-lesson.txt --engine voicebox --tempo 0.85`.
- Lesson word times, from `working_space/`: `ffmpeg -i dialogue/out/{ID}-lesson.mp3 -ac 1 -ar 16000 /tmp/{ID}.wav`, then `PYTHONPATH=animation/common/.tools python3 animation/common/align_words.py dialogue/episodes/{ID}-lesson.txt /tmp/{ID}.wav animation/{ID}-lesson/words.json`. `.tools` is a local, ignored install of `faster-whisper`.
- Lesson video, from `working_space/` (first time: `npm install` in `animation/chalk`): `node animation/chalk/render.mjs animation/{ID}-lesson full vertical` and `full landscape`, `... srt` for subtitles, `node animation/chalk/thumb.mjs animation/{ID}-lesson` for lesson thumbnails and `... animation/{ID}-lesson podcast --story "..."` for the podcast's, both from one `thumb.json`. `stills <format> t1,t2` and `clip <format> t0 t1` preview.
- Do not edit status cells in `courses/*/planning.md` by hand. From the repo root, `uv run skills/create_new_lessons/lesson-academic-spec/scripts/lesson_row.py mark <ID> --project-root .` sets Rồi. `uv run skills/create_new_lessons/correct-lesson-spec/scripts/mark_reviewed.py --spec <spec.md> --project-root .` sets Reviewed.

<!-- /bmad:context -->
