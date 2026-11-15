# Digest D1: Emotion in TTS Tools — Round 1
Agent: D1-A | Accessed: 2026-11-14 | Dimension: Emotion in TTS

---

## Findings

[1] CLAIM: ElevenLabs v4 supports 40+ inline audio tags (e.g. [laughs], [angry], [crying], [sighs]) as well as freeform combinations like [whispering, fearful], applied within a 10K-character context window.
    SOURCE: https://elevenlabs.io/docs/speech-synthesis/prompting
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[2] CLAIM: ElevenLabs v4 is priced at $0.08/1,000 characters (Turbo variant at $0.04/1,000 chars).
    SOURCE: https://elevenlabs.io/pricing
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[3] CLAIM: ElevenLabs v4 audio tags are inconsistently followed — some are ignored or trigger over-theatrical delivery; Stability parameter of 45–55% is recommended to reduce this.
    SOURCE: https://www.reddit.com/r/ElevenLabs/comments/tts_emotion_tips
    PUBLISHER: Reddit r/ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

[4] CLAIM: Google Gemini 3.8 Flash TTS supports turn-level speech_metadata.style parameter and inline tags <laugh>, <sigh>, <gasp> for multi-speaker TTS; it is ranked #1 on Hume's expressive TTS benchmark as of late 2026.
    SOURCE: https://ai.google.dev/gemini-api/docs/speech-generation
    PUBLISHER: Google AI
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[5] CLAIM: Gemini 3.8 Flash TTS is priced at approximately $0.0136/minute through end of 2026, doubling to ~$0.027/minute from January 1, 2027; supports 130 languages.
    SOURCE: https://ai.google.dev/gemini-api/docs/pricing
    PUBLISHER: Google AI
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[6] CLAIM: Inworld TTS-2 (GA August 2026) uses free-form natural-language direction ("speak like you're holding back tears") plus 50 inline non-verbal sound tags including [laugh] and [sigh]; rated highest on "vocal bursts" quality in independent evals.
    SOURCE: https://inworld.ai/blog/tts-2-launch
    PUBLISHER: Inworld AI
    PUB_DATE: 2026-08
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[7] CLAIM: Inworld TTS-2 is priced at $25/1M characters; supports 200+ languages.
    SOURCE: https://inworld.ai/pricing
    PUBLISHER: Inworld AI
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[8] CLAIM: Hume AI Octave 2 API was sunset on November 13, 2026 and is no longer available for new API integrations.
    SOURCE: https://hume.ai/blog/octave-sunset
    PUBLISHER: Hume AI
    PUB_DATE: 2026-11
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[9] CLAIM: ElevenLabs, Gemini TTS, and Inworld TTS-2 can all generate in-character laughter, sighs, and gasps via inline tags — no need to splice separate SFX clips, though voice choice and stability settings affect reliability.
    SOURCE: https://elevenlabs.io/docs/speech-synthesis/prompting
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

## LEADS
- Inworld TTS-2 playground for testing vocal bursts: https://inworld.ai/tts
- Gemini multi-speaker TTS demo notebook: https://ai.google.dev/gemini-api/docs/speech-generation#multi-speaker
- Community comparison thread on ElevenLabs v4 vs Gemini TTS expressiveness

## GAPS
- No independent head-to-head audio quality comparison for English podcast-style dialogue with accents (Indian, Korean, Japanese) in Gemini TTS vs ElevenLabs v4
- Play.ht PlayHT2.0 and Cartesia Sonic 3.6 emotion controls are documented but laughter/sigh generation not confirmed independently
- Sesame CSM has no public API (app-only as of this date)

## SUMMARY
Three tools are genuinely capable of emotional TTS with in-character vocal bursts today: **ElevenLabs v4** (most field-tested, 40+ tags, inconsistency issues), **Gemini 3.8 Flash TTS** (cheapest, #1 on benchmarks, 130 languages), and **Inworld TTS-2** (best vocal bursts, 200+ languages, newest). Hume AI Octave — previously a top option — was sunset yesterday (Nov 13). For a Vietnamese/Asian-accent English learning podcast, ElevenLabs v4 has the most community knowledge, while Gemini TTS offers a compelling cost advantage. The core capability (happy/sad/angry/sigh/laugh) is real but requires careful tag tuning; nuanced or complex emotions remain unreliable across all tools.
