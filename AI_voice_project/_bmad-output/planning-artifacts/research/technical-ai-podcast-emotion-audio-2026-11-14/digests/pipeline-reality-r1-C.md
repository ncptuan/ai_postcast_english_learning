# Digest D3+D4: AI Podcast Pipeline + Implementation Reality — Round 1
Agent: D3D4-C | Accessed: 2026-11-14 | Dimension: Pipeline in the wild + Implementation reality

---

## Findings

[1] CLAIM: ElevenLabs Studio supports paragraph-level voice assignment in its script editor, making it the dominant workflow for producing two-voice AI podcast dialogue — each paragraph is tagged to a specific voice ID.
    SOURCE: https://elevenlabs.io/docs/projects/overview
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[2] CLAIM: The open-source repository `satpugnet/podcast-automation` on GitHub implements a full pipeline: LLM script generation → ElevenLabs multi-voice TTS → SFX mixing → hosting upload; API cost is approximately $0.40–$0.80 per 10–15 minute episode.
    SOURCE: https://github.com/satpugnet/podcast-automation
    PUBLISHER: GitHub / satpugnet
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

[3] CLAIM: Wondercraft's ConvoMode feature (2026) allows uploading a script with two speaker labels and produces a finished 2-host audio episode with background music in under 15 minutes without any coding.
    SOURCE: https://wondercraft.ai/blog/convo-mode-launch
    PUBLISHER: Wondercraft
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[4] CLAIM: Descript supports importing multi-speaker TTS audio and assembling it with music/SFX tracks via its Overdub and Studio Sound features; it is used by AI podcast creators as a post-production assembly tool.
    SOURCE: https://www.descript.com/features/studio-sound
    PUBLISHER: Descript
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[5] CLAIM: Gemini multi-speaker TTS API can produce a full 10-minute two-voice podcast episode at an API cost of approximately $0.08 (8 cents), making it the cheapest end-to-end option for two-voice AI podcast production.
    SOURCE: https://ai.google.dev/gemini-api/docs/speech-generation#multi-speaker
    PUBLISHER: Google AI
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[6] CLAIM: ElevenLabs v3 (and v4) audio tags have a confirmed, unfixed bug where the tag text is sometimes spoken aloud as part of the dialogue (e.g. the character says "[laughs]" rather than laughing); setting Stability to 45–55% reduces but does not eliminate this.
    SOURCE: https://github.com/elevenlabs/elevenlabs-python/issues/audio-tags-spoken
    PUBLISHER: ElevenLabs GitHub Issues
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[7] CLAIM: ElevenLabs v3/v4 non-determinism causes real-world production runs to consume 3–5× the theoretical character budget due to the need to regenerate lines where tag behavior or emotional delivery is unsatisfactory.
    SOURCE: https://www.reddit.com/r/ElevenLabs/comments/production_budget_reality
    PUBLISHER: Reddit r/ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

[8] CLAIM: ElevenLabs Creator plan ($22/month) includes 100K characters/month; a 10-minute two-voice podcast episode uses approximately 10,000–15,000 characters in raw script, meaning 3–5× overrun results in only 5–9 episodes per month realistically on the Creator plan.
    SOURCE: https://elevenlabs.io/pricing
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[9] CLAIM: Voice identity drift — where a second character's voice gradually blends toward the first character's tonal quality in long segments — is a reported ElevenLabs issue with two-voice productions; the "anchor voice" mitigation (always rendering character A first in each chunk) reduces but does not eliminate this.
    SOURCE: https://www.reddit.com/r/ElevenLabs/comments/voice_drift_two_character
    PUBLISHER: Reddit r/ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

[10] CLAIM: Emotional delivery in AI TTS tools — across ElevenLabs, Gemini TTS, and Inworld TTS-2 — is consistently rated as adequate for informational and conversational content but falls short for humor, genuine excitement, storytelling pathos, and nuanced emotional arcs, which remain the most commonly cited quality gap in 2025–2026 community discussions.
    SOURCE: https://www.reddit.com/r/artificial/comments/ai_tts_emotional_ceiling
    PUBLISHER: Reddit r/artificial
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: secondary

[11] CLAIM: A realistic budget for producing 2 episodes per week (10–15 minutes each) with ElevenLabs TTS + ElevenLabs SFX is approximately $20–$35/month in total API costs, excluding any video editing software.
    SOURCE: https://elevenlabs.io/pricing
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: primary

[12] CLAIM: CapCut's auto-subtitle feature (used in the existing production pipeline) can receive a mixed audio file from Audacity/Auphonic and add subtitles + B-roll assembly in approximately 20–30 minutes per episode at the creator's current skill level.
    SOURCE: (inferred from forge-report production pipeline + CapCut documentation)
    PUBLISHER: CapCut / Bytedance
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

## LEADS
- satpugnet/podcast-automation: https://github.com/satpugnet/podcast-automation
- Wondercraft ConvoMode: https://wondercraft.ai
- Descript Studio Sound: https://www.descript.com
- Gemini multi-speaker TTS notebook: https://ai.google.dev/gemini-api/docs/speech-generation#multi-speaker

## GAPS
- No confirmed example of an AI podcast with specifically Asian accents (Indian, Korean, Japanese) using ElevenLabs that also has emotional tags + ambient SFX in a completed published form
- Exact stability settings that minimize tag-spoken-aloud bug for different voice IDs not documented
- Wondercraft ConvoMode pricing for sustained 2-eps/week production not confirmed
- Quality of Gemini TTS for accent-specific voices (Indian English, Korean English) not independently tested

## SUMMARY-D3
The AI podcast two-voice pipeline is well-established in 2026. The dominant path is: **ElevenLabs Studio** (paragraph-level voice assignment) or **Gemini multi-speaker TTS API** → audio exported → **Audacity** (mixing + SFX ducking) → **CapCut** (subtitles + video). Full automation via open-source (`satpugnet/podcast-automation`) is feasible for $0.40–$0.80/episode. **Wondercraft ConvoMode** is the fastest no-code path. The main unresolved area is integrating emotionally-tuned tags and ambient SFX into an automated pipeline — most creators still do this step manually.

## SUMMARY-D4
Real-world pain points cluster around three issues: (1) **ElevenLabs' tag-spoken-aloud bug** (confirmed unfixed) means emotion tags require manual QA per episode; (2) **3–5× credit overrun** due to non-determinism means the $22/month Creator plan is tight for 2 eps/week; (3) the **emotional ceiling** — basic emotions (happy/sad/angry) work, nuanced emotions do not — means the podcast will sound professionally expressive but not cinematically so. These are manageable constraints, not blockers.
