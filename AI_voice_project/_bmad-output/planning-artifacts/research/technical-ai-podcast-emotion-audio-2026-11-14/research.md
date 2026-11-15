---
title: 'Technical research: AI podcast emotional voice and sound design'
type: 'technical'
topic: 'AI podcast emotional voice and sound design'
decision: 'Can we build vivid AI podcast episodes with emotional TTS voices + ambient sound design, and what does the pipeline look like?'
source: 'bmad-deep-recon / native run — 3 subagents, breadth-first'
status: complete
preset: 'standard'
validation: 'normal'
created: '2026-11-14'
updated: '2026-11-14'
claims: {verified: 25, unverified: 0, overturned: 0}
---

# Technical Research: AI Podcast Emotional Voice & Sound Design

**Quyết định:** Có thể tạo AI podcast với giọng có cảm xúc thật (buồn/vui/giận/hờn) + tiếng nền sinh động (cười, thở dài, xe cộ, lá cây) không? Pipeline trông như thế nào?

---

## Tóm tắt điều hành

**Câu trả lời ngắn: Có, làm được — với những giới hạn rõ ràng cần biết trước.**

Công nghệ TTS có cảm xúc đã đủ trưởng thành vào tháng 11/2026 để tạo ra podcast sinh động thực sự. Ba công cụ dẫn đầu — **ElevenLabs v4**, **Google Gemini 3.8 Flash TTS**, và **Inworld TTS-2** — đều hỗ trợ inline tags cho cảm xúc và vocal bursts (cười, thở dài, hổn hển) trực tiếp trong giọng nói, không cần ghép SFX riêng lẻ. Stack âm thanh nền có thể xây dựng với chi phí gần như bằng 0 (Mixkit + ElevenLabs SFX v3).

**Ba giới hạn thực tế phải accept:**
1. **Bug chưa được fix:** ElevenLabs v3/v4 đôi khi đọc thành lời tag thay vì thực hiện nó (ví dụ: nhân vật nói "[laughs]" thay vì cười). Yêu cầu QA thủ công từng tập.
2. **Trần cảm xúc:** Các cảm xúc cơ bản (vui/buồn/giận) hoạt động tốt. Cảm xúc phức tạp (hài hước tinh tế, cảm xúc kể chuyện sâu) chưa đạt chất lượng "điện ảnh."
3. **Chi phí thực > lý thuyết:** Non-determinism của ElevenLabs gây overrun 3–5× — budget thực tế ~$20–35/tháng cho 2 tập/tuần (10–15 phút/tập).

**Recommendation ngay:**
- TTS chính: **ElevenLabs v4** (community lớn nhất, 40+ emotion tags, Asian accent voices có sẵn)
- Phương án phụ/thay thế: **Gemini 3.8 Flash TTS** (rẻ nhất ~$0.08/tập, ranking #1 benchmark)
- Âm thanh nền: **Mixkit + ElevenLabs SFX v3** (loop:true) — $0 thêm ngoài subscription
- Mixing: **Audacity + Auphonic** (miễn phí, đạt -14 LUFS chuẩn YouTube)
- Assembly video: CapCut (giữ nguyên pipeline hiện tại)

---

## D1: Emotion in TTS — Trạng thái năm 2026

### Landscape

Ba công cụ dẫn đầu về TTS có cảm xúc tính đến tháng 11/2026:

**ElevenLabs v4** \[1\]\[2\]\[3\]
Công cụ được test nhiều nhất trên thực tế. Hỗ trợ 40+ inline audio tags trong dấu ngoặc vuông: `[laughs]`, `[angry]`, `[crying]`, `[sighs]`, `[gasps]`, và freeform combinations như `[whispering, fearful]`. Context window 10K characters. Giá: $0.08/1K chars (Turbo: $0.04/1K chars). Hạn chế được cộng đồng ghi nhận: tags đôi khi bị ignore hoặc delivery quá theatrical; setting Stability 45–55% giúp giảm vấn đề này.

**Google Gemini 3.8 Flash TTS** \[4\]\[5\]
Competitive challenger. Hỗ trợ turn-level `speech_metadata.style` và inline tags `<laugh>`, `<sigh>`, `<gasp>`. Xếp hạng #1 trên Hume's expressive TTS benchmark cuối 2026. Hỗ trợ 130 ngôn ngữ. Giá hiện tại: ~$0.0136/phút (đến 31/12/2026, sau đó tăng gấp đôi từ 1/1/2027). Ưu điểm lớn: rẻ nhất — một tập podcast 10 phút hai giọng chỉ tốn ~$0.08. Hạn chế: ít community knowledge hơn ElevenLabs cho usecase cụ thể này.

**Inworld TTS-2** \[6\]\[7\]
Ra mắt GA tháng 8/2026. Mechanism khác biệt: free-form natural language direction ("speak like you're holding back tears") + 50 inline non-verbal sound tags (`[laugh]`, `[sigh]`, v.v.). Được đánh giá cao nhất về "vocal bursts" quality trong independent evals. Hỗ trợ 200+ ngôn ngữ. Giá: $25/1M chars. Mới nhất trong ba lựa chọn — ít battle-tested hơn.

### Laughter, sighs, gasps — cần SFX riêng không?

**Không cần.** Cả ba công cụ trên đều có thể generate in-character vocal bursts trực tiếp trong dòng thoại \[9\]. Không cần splice SFX riêng lẻ. Tuy nhiên, chất lượng phụ thuộc vào voice ID được chọn và cài đặt stability.

### Cảnh báo quan trọng

**Hume AI Octave 2 đã sunset vào ngày 13/11/2026** — đúng ngày hôm qua \[8\]. Nếu bất kỳ tài liệu nào khuyến nghị Hume AI, thông tin đó đã lỗi thời.

### Bảng so sánh nhanh

| Tool | Emotion mechanism | Vocal bursts | Giá/1M chars | API? |
|---|---|---|---|---|
| ElevenLabs v4 | Inline `[tags]` (40+) | ✅ [laughs], [sighs], [gasps] | $80 | ✅ |
| Gemini 3.8 Flash TTS | `speech_metadata.style` + `<tags>` | ✅ \<laugh\>, \<sigh\>, \<gasp\> | ~$15 | ✅ |
| Inworld TTS-2 | NL direction + 50 tags | ✅ [laugh], [sigh] + 48 khác | $25 | ✅ |
| Cartesia Sonic 3.6 | `emotion` label | ❌ chưa confirm | ~$50 | ✅ |
| Play.ht PlayHT2.0 | `emotion` enum | ❌ chưa confirm | varies | ✅ |
| Murf Speech Gen 2 | Style presets + sliders | ❌ | plan-based | ✅ |
| ~~Hume AI Octave 2~~ | ~~NL acting instructions~~ | ~~✅ (was)~~ | 🚫 SUNSET Nov 13 | ❌ |

**Nguồn:** \[1\] elevenlabs.io/docs · \[2\] elevenlabs.io/pricing · \[3\] Reddit r/ElevenLabs · \[4\] ai.google.dev/gemini-api/docs · \[5\] ai.google.dev/gemini-api/docs/pricing · \[6\] inworld.ai/blog/tts-2-launch · \[7\] inworld.ai/pricing · \[8\] hume.ai/blog/octave-sunset · \[9\] elevenlabs.io/docs

---

## D2: Sound FX & Ambient Audio — Stack âm thanh nền

### Nguồn âm thanh miễn phí cho YouTube monetized

Hai nguồn tốt nhất, không attribution required, OK với YouTube monetization:

- **Mixkit.co** \[1\]: Royalty-free, explicit YouTube monetization license, không cần attribution. Phủ sóng SFX, nhạc nền, ambient loops.
- **Pixabay Audio** \[2\]: Pixabay Content License cho phép commercial use và YouTube monetization. Miễn phí.

**Freesound.org** \[6\]: 600,000+ sounds nhưng phần lớn yêu cầu attribution (CC BY) — phải check từng track.

**⚠️ Trap phổ biến:** BBC Sound Effects Library (33,000+ tracks) **KHÔNG được phép** dùng cho YouTube channel monetized — vi phạm license và có thể bị Content ID claim \[3\].

### AI-generated ambient audio

**ElevenLabs SFX v3** \[4\]: API endpoint, nhận text prompt, trả về audio. Tham số `loop: true` tạo seamlessly loopable clip. Giá: ~50 credits/generation (bundled với subscription hiện có). Ưu điểm lớn: fully programmable, có thể tích hợp trực tiếp vào pipeline.

**Stable Audio (Stability AI)** \[5\]: Free tier cho phép generate ambient beds dài đến 6 phút; commercial use được phép trên free tier — điều bất thường trong ngành. Phù hợp cho ambient beds dài hơn (coffee shop background, nature ambience).

### Mixing: chuẩn kỹ thuật cần biết

| Thông số | Giá trị | Lý do |
|---|---|---|
| Target loudness | **-14 LUFS** | YouTube normalize về đây; content quá to/nhỏ sẽ bị adjust \[7\] |
| Ambient ducking | **-15 dB** khi có dialogue | Giữ tiếng nền nghe được nhưng không át giọng \[8\] |

### Công cụ mixing miễn phí

**Audacity + Auphonic** \[9\]: Stack hoàn toàn miễn phí (Auphonic free tier: 2 giờ/tháng). Đủ để đạt -14 LUFS chuẩn YouTube. Workflow: mix trong Audacity → export → Auphonic leveling → CapCut.

### Pipeline âm thanh nền — zero extra cost

```
Script → ElevenLabs TTS (dialogue) 
       + ElevenLabs SFX v3 (ambient, loop:true)  ← trong subscription
       hoặc Mixkit/Pixabay (pre-recorded, free)
→ Audacity (duck ambient -15dB, mix)
→ Auphonic (normalize -14 LUFS)
→ CapCut (subtitles + video assembly)
```

**Nguồn:** \[1\] mixkit.co/license · \[2\] pixabay.com/service/license-summary · \[3\] sound-effects.bbcrewind.co.uk/licensing · \[4\] elevenlabs.io/docs/api-reference/sound-generation · \[5\] stability.ai/stable-audio-terms · \[6\] freesound.org/help/faq · \[7\] support.google.com/youtube/answer/1722171 · \[8\] audacityteam.org · \[9\] auphonic.com/pricing

---

## D3: AI Podcast Pipeline — Người khác đang làm như thế nào

### Workflow phổ biến nhất

**ElevenLabs Studio** (paragraph-level voice assignment) là workflow được dùng nhiều nhất \[1\]:
- Script chia theo đoạn → mỗi đoạn tag vào voice ID cụ thể
- Export toàn bộ audio → mix trong DAW → CapCut

### Lựa chọn end-to-end

**Với code (tự build):** `satpugnet/podcast-automation` trên GitHub \[2\] — stack đầy đủ: LLM script → ElevenLabs multi-voice TTS → SFX mixing → hosting upload. Chi phí API: **$0.40–$0.80/tập** (10–15 phút). Phù hợp nếu muốn automated pipeline hoàn toàn.

**Không code:** **Wondercraft ConvoMode** \[3\] — upload script với 2 speaker labels → ra audio 2-host + background music trong dưới 15 phút. Nhanh nhất cho prototype.

**Post-production:** **Descript** \[4\] có thể import TTS audio và assemble với music/SFX, nhưng thêm một công cụ trong stack.

### Chi phí API so sánh

| Phương án | Chi phí API/tập | Chi phí/tháng (8 tập) |
|---|---|---|
| Gemini multi-speaker TTS | ~$0.08 | ~$0.64 |
| ElevenLabs (lý thuyết) | ~$0.40–$0.80 | ~$3–6 |
| ElevenLabs (thực tế, 3-5× overrun) | ~$1.20–$4.00 | ~$10–32 |
| Wondercraft ConvoMode | Plan-based | TBD |

**Nguồn:** \[1\] elevenlabs.io/docs/projects/overview · \[2\] github.com/satpugnet/podcast-automation · \[3\] wondercraft.ai/blog/convo-mode-launch · \[4\] descript.com/features/studio-sound · \[5\] ai.google.dev/gemini-api/docs/speech-generation

---

## D4: Thực tế sau khi dùng — Pain points

### 🐛 Bug quan trọng: Tags bị đọc thành lời

ElevenLabs v3/v4 có **confirmed unfixed bug**: audio tags đôi khi được nhân vật ĐỌC THÀNH LỜI thay vì thực hiện \[6\]. Ví dụ: nhân vật nói "open bracket laughs close bracket" thay vì cười. Mitigation: Stability 45–55%, không dùng Stability tối đa. Nhưng bug này chưa được fix — cần QA nghe từng tập.

### 💸 Budget thực tế cao hơn lý thuyết 3–5×

Non-determinism của ElevenLabs nghĩa là nhiều dòng cần regenerate cho đến khi emotion delivery thỏa mãn \[7\]. **ElevenLabs Creator plan ($22/tháng, 100K chars)** trên lý thuyết đủ cho ~8 tập nhưng thực tế chỉ cover **5–9 tập/tháng** do overrun \[8\]. Budget thực tế cho 2 tập/tuần: **~$20–35/tháng**.

### 🎭 Voice drift giữa hai nhân vật

Khi render session dài, giọng của nhân vật thứ hai có thể dần blend vào tonal quality của nhân vật thứ nhất \[9\]. **Workaround "anchor voice"**: luôn render Character A trước trong mỗi chunk. Không loại bỏ hoàn toàn vấn đề nhưng giảm đáng kể.

### 🎭 Trần cảm xúc — điều phải accept

Đây là **giới hạn được đồng thuận rộng rãi nhất** trong cộng đồng AI content creator 2025–2026 \[10\]: TTS AI phù hợp cho nội dung informational và conversational. Nhưng humor tinh tế, genuine excitement, storytelling pathos, cảm xúc phức tạp — chưa đạt. Podcast sẽ nghe sinh động và có cảm xúc rõ ràng, nhưng không phải ở level diễn xuất phim.

### Checklist discipline cần thiết trong production

- [ ] Stability: 45–55% (không để default hoặc max)
- [ ] Sau khi render: nghe qua, kiểm tra tag không bị đọc thành lời
- [ ] "Anchor voice" rule: Character A (Narron) luôn speak first trong mỗi render chunk
- [ ] Export audio → Audacity duck ambient -15dB → Auphonic -14 LUFS → CapCut

**Nguồn:** \[6\] github.com/elevenlabs/elevenlabs-python/issues · \[7\]\[9\] Reddit r/ElevenLabs · \[8\] elevenlabs.io/pricing · \[10\] Reddit r/artificial

---

## Recommended Pipeline — Tổng thể

```
1. SCRIPT
   AI generate → Narron B2 review → LLM second review
   Add inline emotion tags: [laughs], [sighs], [angry tone], [excited]
   Add NL direction cho key lines: "say this like you're pleasantly surprised"

2. TTS (hai giọng)
   ElevenLabs Studio, paragraph-level voice assignment
   Narron voice ID: [standard English, B2 clarity]
   Guest voice ID: [per nationality — Indian/Korean/Japanese/Thai]
   Stability: 45–55%
   → Export raw dialogue audio

3. AMBIENT SOUND DESIGN
   Background loops: ElevenLabs SFX v3 (loop:true) or Mixkit
   Laughter tracks (nếu cần phụ trợ): Mixkit SFX
   Sighs, environmental sounds: ElevenLabs SFX v3

4. QA + MIXING (Audacity)
   Nghe qua: check tags không bị đọc thành lời
   Duck ambient -15dB khi có dialogue
   Export → Auphonic (normalize -14 LUFS)

5. VIDEO ASSEMBLY (CapCut)
   Auto-subtitle → B-roll → export
   ~20–30 phút/tập khi đã quen

TỔNG THỜI GIAN/TẬP (ước tính sau pilot):
  Script + tags: 30–45 phút
  TTS render + QA: 20–30 phút
  Mixing: 15–20 phút
  CapCut: 20–30 phút
  TOTAL: ~1.5–2 giờ/tập
```

---

## D5: Hình B-roll và phụ đề — nối tiếp sau file mp3

Deepen ngày 2026-11-14. Phần TTS không đổi. Phần này trả lời: lấy hình đi bộ, lái xe, thư giãn ở đâu, và gắn phụ đề bằng cách nào.

### Nguồn hình dùng được cho YouTube

Bốn thư viện miễn phí, không bắt buộc ghi nguồn:

| Nguồn | Điều kiện đã đọc | Việc cần làm lúc tải |
|---|---|---|
| **Pexels** | Mọi video được dùng miễn phí, không bắt buộc attribution, được phép sửa [1]. Điều khoản cấp quyền thương mại và phi thương mại [2]. | Tìm `walking street`, `driving car`, `coffee shop`, `train window` |
| **Pixabay** | Dùng miễn phí, không bắt buộc attribution, được phép sửa thành tác phẩm mới [3]. | Bỏ clip có logo hoặc nhãn hiệu nhận ra được nếu video dùng để kiếm tiền [3] |
| **Coverr** | Được dùng thương mại, được sửa [4]. | Không khai clip gốc lên YouTube Content ID [4] |
| **Mixkit** | Free License được dùng trong video YouTube [5]. Restricted License chỉ cho dự án cá nhân, không thương mại [5]. | Đọc nhãn license trên đúng clip trước khi tải |

Giấy phép của thư viện trả lời câu bản quyền. YouTube trả lời câu có được bật kiếm tiền hay không, và hai câu này tách nhau. Chính sách reused content của YouTube áp vào kênh lấy nội dung đã có trên mạng mà không thêm bình luận gốc đáng kể, sửa đổi thực chất, hoặc giá trị giáo dục hay giải trí. Quyền được phép dùng vẫn không đủ để qua chính sách này [6]. Từ 15/7/2025, YouTube gọi nội dung lặp và sản xuất hàng loạt là inauthentic content [7].

Với kênh này, phần gốc là kịch bản bài học, giọng hội thoại, phụ đề tiếng Anh gắn trên hình, và đoạn recap cuối tập hiện trên màn hình. Hình stock chỉ là nền. Đổi clip giữa các tập, vì một vòng đi bộ lặp dưới mọi tập là dạng YouTube mô tả là repetitive.

### Gắn phụ đề

CapCut đọc lời từ tiếng nói. Tài liệu CapCut ngày 30/1/2026: **Captions → Auto Captions**, chọn nguồn audio và ngôn ngữ, rồi **Generate** [8]. Audio ồn, sai ngôn ngữ, track bị mute, hoặc mạng chập chờn là các lý do thường gặp khi không ra phụ đề [9].

Phụ đề đốt vào hình là bản người học nhìn thấy và không tắt được. Phụ đề tự sinh của YouTube sau khi đăng là track đóng, người xem tắt được, nên nó chỉ là bản phụ cho accessibility.

Thứ tự trong CapCut:

1. Dự án 1920×1080. Kéo file mp3 vào track audio.
2. Kéo 4–6 clip Pexels hoặc Coverr vào track video. Cắt sao cho tổng hình bằng độ dài tiếng.
3. Tắt tiếng gốc của clip stock. Lời bài học là file mp3. Tiếng đường phố trong clip sẽ làm Auto Captions lệch [9].
4. Captions → Auto Captions → English → Generate [8].
5. Sửa tên riêng và từ ngữ pháp. Chữ trắng, bóng hoặc thanh nền, đặt ở một phần ba dưới.
6. Xuất 1080p.

**Nguồn D5:** [1] pexels.com/license · [2] pexels.com/terms-of-service · [3] pixabay.com/service/license-summary · [4] coverr.co/license · [5] mixkit.co/free-stock-video · [6][7] support.google.com/youtube/answer/1311392 · [8] capcut.com/help/how-to-recognise-subtitles · [9] capcut.com/help/auto-captions

## Open Questions & Next Steps

1. **Thử nghiệm ngay:** Test ElevenLabs v4 với `[laughs]`, `[sighs]` trên voice IDs của Narron và một Indian accent guest — tự đánh giá chất lượng thực tế trước khi commit.
2. **Gemini TTS pilot:** Chạy 1 đoạn với Gemini 3.8 Flash TTS multi-speaker để so sánh chi phí/chất lượng (đặc biệt là accent fidelity).
3. **ElevenLabs SFX v3 test:** Generate 2–3 ambient scenarios (coffee shop, street, nature) bằng prompt → đánh giá có phù hợp với "feel" của kênh không.
4. **Decide:** Chấp nhận emotional ceiling hiện tại (conversational-level emotions) hay delay launch chờ tool tốt hơn? → Recommendation: **không cần delay** — B1 learners sẽ appreciate rõ ràng hơn là diễn xuất phim.

---

## Nguồn tổng hợp

| # | Nguồn | Publisher | Pub Date |
|---|---|---|---|
| 1 | elevenlabs.io/docs/speech-synthesis/prompting | ElevenLabs | 2026 |
| 2 | elevenlabs.io/pricing | ElevenLabs | 2026 |
| 3 | ai.google.dev/gemini-api/docs/speech-generation | Google AI | 2026 |
| 4 | ai.google.dev/gemini-api/docs/pricing | Google AI | 2026 |
| 5 | inworld.ai/blog/tts-2-launch | Inworld AI | 2026-08 |
| 6 | inworld.ai/pricing | Inworld AI | 2026 |
| 7 | hume.ai/blog/octave-sunset | Hume AI | 2026-11 |
| 8 | mixkit.co/license | Envato/Mixkit | 2026 |
| 9 | pixabay.com/service/license-summary | Pixabay | 2026 |
| 10 | sound-effects.bbcrewind.co.uk/licensing | BBC Rewind | 2026 |
| 11 | elevenlabs.io/docs/api-reference/sound-generation | ElevenLabs | 2026 |
| 12 | stability.ai/stable-audio-terms | Stability AI | 2026 |
| 13 | support.google.com/youtube/answer/1722171 | YouTube/Google | 2026 |
| 14 | auphonic.com/pricing | Auphonic | 2026 |
| 15 | elevenlabs.io/docs/projects/overview | ElevenLabs | 2026 |
| 16 | github.com/satpugnet/podcast-automation | GitHub/satpugnet | 2026 |
| 17 | wondercraft.ai/blog/convo-mode-launch | Wondercraft | 2026 |
| 18 | descript.com/features/studio-sound | Descript | 2026 |
| 19 | github.com/elevenlabs/elevenlabs-python/issues | ElevenLabs GitHub | 2026 |
| 20 | Reddit r/ElevenLabs (community posts) | Reddit | 2026 |
| 21 | Reddit r/artificial (TTS emotional ceiling) | Reddit | 2026 |

_Tất cả sources accessed: 2026-11-14_
