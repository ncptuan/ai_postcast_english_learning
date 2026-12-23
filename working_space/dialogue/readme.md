
1. Lấy API key
Mở 
https://elevenlabs.io/app/settings/api-keys, bấm Create API key, copy key. Key chỉ hiện một lần.

2. Lấy voice ID của hai giọng vừa nghe
Vào Voices trên sidebar. Mở Roger và Jack John. Voice ID nằm trong URL sau voiceId=, hoặc trong menu của giọng có mục Copy voice ID.

3. Điền vào hai file
Trong terminal:
cd /Users/tuanngo/Documents/Work/github/ai_postcast_english_learning/working_space/dialogue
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
python3 render_dialogue.py episodes/episode.example.txt

File ra tại working_space/dialogue/out/episode.example.mp3. Mở file đó và nghe. Bốn câu mẫu này là một request, nên chưa cần ffmpeg.
Kịch bản riêng thì copy episode.example.txt thành file mới, viết thêm dòng Narron: / Kelvin:, rồi chạy:
python3 render_dialogue.py episodes/ten-tap.txt
Tập dài bị cắt thành nhiều phần. Máy chưa có ffmpeg, nên ghép mp3 sẽ kém sạch. Cài một lần:
brew install ffmpeg
Sau đó chạy lại lệnh trên.

Dùng Voicebox (chạy trên máy, không tốn phí) thay ElevenLabs: thêm `--engine voicebox`. Xem `working_space/docs/voicebox-huong-dan.md`.
