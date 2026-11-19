<!-- bmad:context -->
<!-- Verified 2026-11-19 against e75ecfc. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## Narron

Narron is an English-learning podcast and its videos. Product files live in `AI_voice_project/`: Vietnamese lesson specs, English spoken scripts, ElevenLabs audio, and the renderer in `working_space/animation/common`. Planning tables are in `AI_voice_project/working_space/courses/`. The episode contract is `AI_voice_project/_bmad-output/specs/spec-nguon-kich-ban/SPEC.md`. In the Narron skills, `{project-root}` is `AI_voice_project/`, not this git root.

## Where things are

- When a file in `AI_voice_project/working_space/rules/` disagrees with the spec, follow the spec.
- Path C2 specs and conversations stay in `AI_voice_project/working_space/lesson_plan/beginning_to_c2/`. The listening course stays in `AI_voice_project/working_space/lesson_plan/english-listening-speaking-practice/`. Write each episode in its own course folder.
- One episode is `lesson_plan/{course}/conversations/{ID}/scenario.md`, `guest_into.md`, and `AI_voice_project/working_space/dialogue/episodes/{ID}.txt`. The txt file is spoken turns only (`Name: [tag] words`).
- Edit a Narron skill in `AI_voice_project/skills/<name>/`, then copy it to `AI_voice_project/.claude/skills/` and `AI_voice_project/.agents/skills/`. Loaders read the copies.

## Running and verifying

- From the git root, render audio with `python3 AI_voice_project/working_space/dialogue/render_dialogue.py AI_voice_project/working_space/dialogue/episodes/{ID}.txt`. The script reads `ELEVENLABS_API_KEY` from `dialogue/.env` and speaker keys from `dialogue/voices.json`, both beside the script. Without `ffmpeg` on `PATH`, parts are concatenated and speech is not slowed.
- From the git root, render both videos with `node AI_voice_project/working_space/animation/common/render_episode.mjs AI_voice_project/working_space/animation/{ID} both`. There is no npm script. Align and the cue check are in `AI_voice_project/skills/narron-video/SKILL.md`.
- Do not edit status cells in `courses/*/planning.md` by hand. From the git root, `uv run AI_voice_project/skills/lesson-academic-spec/scripts/lesson_row.py mark <ID> --project-root AI_voice_project` sets Rồi. `uv run AI_voice_project/skills/correct-lesson-spec/scripts/mark_reviewed.py --spec <spec.md> --project-root AI_voice_project` sets Reviewed.

<!-- /bmad:context -->
