# Tạo audio cho một tập

Có hai cách. Cả hai đọc `episodes/scenario/{ID}/script/{ID}.txt` và ghi ra `episodes/scenario/{ID}/audio/{ID}.mp3`, nên bước làm video không đổi.

| Cách | Chi phí | Giọng gán ở |
|---|---|---|
| **Voicebox** (chạy trên máy) | Không tốn phí | `voicebox_voices.json`; lesson: `lesson_voices.json` |
| **ElevenLabs** (mặc định của script) | Tính phí | `voices.json` |

Các lệnh ở mục A chạy từ **gốc repo**.

## A. Voicebox

### Cài một lần

1. Cài Voicebox theo `working-space/docs/voicebox-huong-dan.md`, mục 5.
2. Cài ffmpeg: `brew install ffmpeg`.
3. Trong app, tải hai model **Kokoro** và **Chatterbox Turbo**. Tải lần lượt, xong model này mới tải model kia.
4. Bấm **Import Voice**, chọn `working-space/tools/voice/profile-narron.voicebox.zip`. Giọng phải có tên đúng là `Narron`. Máy đã có giọng này thì bỏ qua.

### Chạy thử

Mở app Voicebox, rồi chạy:

```bash
python3 working-space/tools/voice/render_dialogue.py working-space/tools/voice/episode.example.txt \
  --engine voicebox --out working-space/tools/voice/out/voicebox-test/example.mp3

afplay working-space/tools/voice/out/voicebox-test/example.mp3
```

### Chạy một tập

```bash
python3 working-space/tools/voice/render_dialogue.py working-space/episodes/scenario/{ID}/script/{ID}.txt --engine voicebox
```

Thay `{ID}` bằng mã tập, ví dụ `A2-02`. Nhớ có `--engine voicebox`, nếu không script sẽ gọi ElevenLabs và tính phí.

| Tuỳ chọn | Tác dụng |
|---|---|
| `--force` | Ghi đè mp3 đã có. Không có nó, script dừng để giữ bản cũ |
| `--out <file.mp3>` | Ghi ra file khác, để so với bản cũ |
| `--tempo 0.85` | Đọc chậm hơn cho riêng lần chạy này. Lesson dùng mức này |

### Khoảng lặng

Một dòng riêng `[pause 3]` chèn 3 giây lặng sau lượt ngay trên nó. Dùng được với cả Voicebox và ElevenLabs, và cần ffmpeg.

### Giọng

- Podcast: Narron dùng giọng clone, chạy bằng Chatterbox Turbo.
- Lesson: không dùng giọng Narron. Kịch bản ghi `Teacher:`, và `lesson_voices.json` gán nhãn đó cho giọng Mỹ chuẩn `af_heart` (Kokoro). Muốn đổi giọng cho mọi lesson, sửa một dòng trong file này. Giọng này đọc lại một câu luôn y hệt, muốn khác thì sửa lời.
- Khách dùng giọng Kokoro, chọn theo giới tính và tuổi. Skill `narron-episode` tự thêm khách mới vào `voicebox_voices.json`. Danh sách giọng được chọn nằm ở `kokoro_pool.json`.
- Muốn đổi giọng một khách, sửa `voice_id` của họ trong `voicebox_voices.json`. Nghe mẫu các giọng ở `out/voicebox-test/kokoro-voices/` (thư mục này không theo git).
- Voicebox không giả accent theo quốc tịch. Tập nào cần đúng accent thì dùng ElevenLabs.

### Sửa một câu

Chạy lại chỉ sinh những câu đã đổi lời hoặc đổi giọng, các câu khác lấy từ `audio/{ID}-voicebox-parts/` trong thư mục của tập. Muốn đọc lại một câu mà không đổi lời, xoá file của câu đó trong thư mục này rồi chạy lại kèm `--force`.

### Khi bị lỗi

| Hiện tượng | Cách xử lý |
|---|---|
| `Cannot reach Voicebox` | Mở app Voicebox |
| `Voicebox has no voice named 'Narron'` | Import file giọng ở bước 4 |
| `Line has no known speaker` | Thêm nhân vật đó vào `voicebox_voices.json` |
| `already exists` | Thêm `--force` hoặc `--out` |
| Lỗi lạ khi sinh giọng (`Unexpected result type`) | Tắt app, chạy `lsof -ti :17493` rồi `kill` PID đó, mở lại app |

## B. ElevenLabs

1. Lấy API key
Mở 
https://elevenlabs.io/app/settings/api-keys, bấm Create API key, copy key. Key chỉ hiện một lần.

2. Lấy voice ID của hai giọng vừa nghe
Vào Voices trên sidebar. Mở Roger và Jack John. Voice ID nằm trong URL sau voiceId=, hoặc trong menu của giọng có mục Copy voice ID.

3. Điền vào hai file
Trong terminal:
cd /Users/tuanngo/Documents/Work/github/ai_postcast_english_learning/working-space/tools/voice
cp .env.example .env
cp voices.example.json voices.json
Sửa .env:
ELEVENLABS_API_KEY=sk_key_vừa_copy
Sửa voices.json:
{
  "Narron": "voice_id_của_Roger",
  "Kelvin": "voice_id_của_Jack_John"
}
Tên Narron và Kelvin phải trùng với tên ở đầu mỗi dòng trong kịch bản.

4. Chạy thử
python3 render_dialogue.py episode.example.txt

File ra tại working-space/tools/voice/out/episode.example.mp3. Mở file đó và nghe. Bốn câu mẫu này là một request, nên chưa cần ffmpeg.
Kịch bản riêng thì copy episode.example.txt thành file mới, viết thêm dòng Narron: / Kelvin:, rồi chạy:
python3 render_dialogue.py ten-tap.txt
Tập dài bị cắt thành nhiều phần. Máy chưa có ffmpeg, nên ghép mp3 sẽ kém sạch. Cài một lần:
brew install ffmpeg
Sau đó chạy lại lệnh trên.
