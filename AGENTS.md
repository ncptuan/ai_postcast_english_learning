<!-- bmad:context -->
<!-- Verified 2026-11-19 against e75ecfc. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## Narron

Narron is an English-learning podcast and its videos. Product files live in this repo root: Vietnamese lesson specs, English spoken scripts, ElevenLabs audio, and the renderer in `working_space/animation/common`. Planning tables are in `working_space/courses/`. The episode contract is `_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`. In the Narron skills, `{project-root}` is this git root.

## Where things are

- When a file in `working_space/rules/` disagrees with the spec, follow the spec.
- Path C2 specs and conversations stay in `working_space/lesson_plan/beginning_to_c2/`. The listening course stays in `working_space/lesson_plan/english-listening-speaking-practice/`. Write each episode in its own course folder.
- One episode is `lesson_plan/{course}/conversations/{ID}/scenario.md`, `guest_into.md`, and `working_space/dialogue/episodes/{ID}.txt`. The txt file is spoken turns only (`Name: [tag] words`).
- Edit a Narron skill in `skills/<group>/<name>/`, then copy it to `.claude/skills/` and `.agents/skills/`. Loaders read the copies.

## Running and verifying

- From the repo root, render audio with `python3 working_space/dialogue/render_dialogue.py working_space/dialogue/episodes/{ID}.txt`. The script reads `ELEVENLABS_API_KEY` from `dialogue/.env` and speaker keys from `dialogue/voices.json`, both beside the script. Without `ffmpeg` on `PATH`, parts are concatenated and speech is not slowed.
- From the repo root, render both videos with `node working_space/animation/common/render_episode.mjs working_space/animation/{ID} both`. There is no npm script. Align and the cue check are in `skills/create_video_and_thumbnails/narron-video/SKILL.md`.
- Do not edit status cells in `courses/*/planning.md` by hand. From the repo root, `uv run skills/create_new_lessons/lesson-academic-spec/scripts/lesson_row.py mark <ID> --project-root .` sets Rồi. `uv run skills/create_new_lessons/correct-lesson-spec/scripts/mark_reviewed.py --spec <spec.md> --project-root .` sets Reviewed.

<!-- /bmad:context -->
