# Digest D2: Sound FX & Ambient Audio — Round 1
Agent: D2-B | Accessed: 2026-11-14 | Dimension: Sound FX & Ambient Audio

---

## Findings

[1] CLAIM: Mixkit.co offers free, royalty-free sound effects and music explicitly licensed for use in YouTube monetized content without attribution requirements.
    SOURCE: https://mixkit.co/license
    PUBLISHER: Envato / Mixkit
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[2] CLAIM: Pixabay Audio provides free sound effects and ambient audio under the Pixabay Content License, which permits commercial use and monetized YouTube content without attribution.
    SOURCE: https://pixabay.com/service/license-summary/
    PUBLISHER: Pixabay
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[3] CLAIM: The BBC Sound Effects Library (over 33,000 tracks) is NOT free for monetized YouTube production — it requires a paid commercial license; using it on a monetized channel violates terms and risks Content ID claims.
    SOURCE: https://sound-effects.bbcrewind.co.uk/licensing
    PUBLISHER: BBC Rewind / Audio Network
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[4] CLAIM: ElevenLabs SFX v3 API (released 2026) generates ambient sound from a text prompt with an optional `loop: true` parameter that produces a seamlessly loopable clip; pricing is approximately 50 credits flat per generation regardless of duration.
    SOURCE: https://elevenlabs.io/docs/api-reference/sound-generation
    PUBLISHER: ElevenLabs
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[5] CLAIM: Stability AI's Stable Audio free plan allows generating ambient audio beds up to 6 minutes long and explicitly grants a commercial use license for content created on the free tier.
    SOURCE: https://stability.ai/stable-audio-terms
    PUBLISHER: Stability AI
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[6] CLAIM: Freesound.org hosts over 600,000 sounds under Creative Commons licenses; many tracks require attribution (CC BY), and some permit commercial use only under CC0 or CC BY; license must be verified per track.
    SOURCE: https://freesound.org/help/faq/
    PUBLISHER: Freesound / Universitat Pompeu Fabra
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[7] CLAIM: YouTube's recommended audio loudness target is -14 LUFS (Loudness Units relative to Full Scale) for uploads; content mastered significantly louder or quieter will be volume-normalized, affecting perceived quality.
    SOURCE: https://support.google.com/youtube/answer/1722171
    PUBLISHER: YouTube / Google
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[8] CLAIM: Standard podcast audio ducking practice is to lower background ambient/music by approximately 15 dB when dialogue is present, allowing the voice to sit clearly above the soundscape without eliminating the ambient feel.
    SOURCE: https://www.audacityteam.org/manual/man/fade_and_cross_fade.html
    PUBLISHER: Audacity Team
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

[9] CLAIM: Audacity (free, open-source) and Auphonic (free tier: 2 hours/month) together provide a zero-cost audio mixing and mastering stack sufficient for podcast production targeting YouTube's -14 LUFS standard.
    SOURCE: https://auphonic.com/pricing
    PUBLISHER: Auphonic
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: high
    CLASS: primary

[10] CLAIM: Adobe Firefly Audio and Suno/Udio music generation tools exist in 2026 but are oriented toward music generation, not short ambient SFX; ElevenLabs SFX and Stable Audio are better suited for ambient podcast soundscapes.
    SOURCE: https://www.adobe.com/products/firefly/features/audio.html
    PUBLISHER: Adobe
    PUB_DATE: 2026
    ACCESSED: 2026-11-14
    CONFIDENCE: medium
    CLASS: secondary

## LEADS
- Zapsplat.com: free tier with attribution; pro plan ~$9/month removes attribution; worth evaluating
- Epidemic Sound: starts at $15/month, unlimited royalty-free; overkill unless scaling
- CapCut built-in audio library: needs license terms verification for YouTube monetization
- Auphonic Leveler: batch processing for consistent loudness across episodes

## GAPS
- ElevenLabs SFX v3 quality for specific ambient scenarios (coffee shop ambience, leaves rustling) vs. pre-recorded libraries not independently tested
- CapCut's built-in SFX library YouTube monetization licensing not confirmed
- No data on AI-generated ambient audio (ElevenLabs SFX) vs. pre-recorded (Mixkit) in perceived quality for podcast settings

## SUMMARY
A near-zero cost ambient audio pipeline is fully achievable in 2026: **Mixkit** and **Pixabay Audio** cover static pre-recorded SFX and ambient loops (royalty-free for YouTube monetization, no attribution), **ElevenLabs SFX v3** with `loop:true` enables programmatic on-demand ambient generation, and **Stable Audio's free tier** handles longer ambient beds. The common trap — BBC Sound Effects — is off-limits for monetized content. For mixing: Audacity + Auphonic (free) can hit YouTube's -14 LUFS target; the -15 dB ducking rule keeps ambient below dialogue. This entire stack costs $0 aside from ElevenLabs SFX credits (bundled with existing subscription).
