# Voicebox: tạo giọng nói trên máy, thay cho ElevenLabs

Tài liệu cho người muốn dùng Voicebox trong một dự án mới. Nội dung dựa trên đợt thử nghiệm tháng 12/2026 với Voicebox **v0.7.3**, trên MacBook **M3 Pro, 18GB RAM, macOS 15.6.1**. Máy khác hoặc bản khác có thể cho kết quả khác.

## 1. Kết luận

| Nhu cầu | Engine | Lý do |
|---|---|---|
| Giọng khách mời | **Kokoro** | Nhanh, nhẹ (khoảng 310MB), có sẵn nhiều giọng tiếng Anh |
| Clone giọng từ một đoạn mẫu | **Chatterbox Turbo** | Đủ nhanh, clone được, có tag âm thanh |

Người làm dự án đã nghe các file mẫu và hài lòng về chất lượng. Chưa sinh tập dài nào, nên chưa biết nhịp hội thoại khi ghép nhiều lượt thoại có tự nhiên không.

## 2. Voicebox là gì

- Repo: https://github.com/jamiepine/voicebox
- App chạy trên máy, gom nhiều model TTS, có REST API tại `http://127.0.0.1:17493`. Không tốn phí theo ký tự.
- Mã nguồn theo MIT. Bản cài sẵn phân phối theo GPL-3.0 vì kèm một số thành phần GPL.
- API **không có xác thực**. Không mở cổng này ra mạng.
- Theo README, 0.7 là bản cuối còn hỗ trợ Mac chip Intel.

## 3. Cách nghiên cứu (làm lại được cho công cụ khác)

1. **Đọc nguồn gốc:** README, `requirements.txt`, LICENSE, trang release, issue, và code định nghĩa request (`backend/models.py`). Tài liệu của dự án có chỗ cũ hoặc mâu thuẫn nhau.
2. **Kiểm tra giấy phép của từng model**, không chỉ của app.
3. **Khảo sát nhu cầu của mình:** số ký tự mỗi tập, số nhân vật, các tag cảm xúc đang dùng, bước nào phía sau đọc file audio.
4. **Kiểm tra máy:** chip, RAM, ổ đĩa.
5. **Thử bằng câu ngắn**, chạy từng engine một, ghi lại thời gian sinh và độ dài audio.
6. **Nghe file mẫu** rồi mới quyết định.
7. Đọc tài liệu API của bản đang chạy tại `http://127.0.0.1:17493/docs` hoặc `/openapi.json`.

## 4. So sánh engine

| Engine | Giấy phép model | Dùng thương mại | Giọng | Ghi chú |
|---|---|---|---|---|
| Kokoro 82M | Apache-2.0 | Được | Giọng có sẵn (28 giọng tiếng Anh) | Không clone được |
| Chatterbox Turbo | MIT | Được | Clone | Chỉ tiếng Anh |
| Qwen CustomVoice 1.7B | Apache-2.0 | Được | 9 giọng có sẵn, 2 giọng bản ngữ Anh | Nhận `instruct` để chỉ đạo cách đọc |
| Qwen3-TTS Base 1.7B | Apache-2.0 | Được | Clone | Quá chậm trên máy thử |
| OmniVoice | CC-BY-NC | **Không** | Clone | Không dùng cho nội dung kiếm tiền |

Giấy phép lấy theo bảng trong README của Voicebox. Đọc lại điều khoản gốc của model trước khi phát hành thương mại.

### Tốc độ đo được

| Engine | Thời gian cho câu khoảng 5 giây |
|---|---|
| Kokoro | 4 giây (lần đầu 24 giây, gồm nạp model) |
| Chatterbox Turbo | 6–12 giây |
| Qwen CustomVoice | 14–30 giây |
| Qwen3-TTS clone | 215–265 giây |

Đây là số đo trên vài câu ngắn, không phải cả tập.

### Tag cảm xúc

Theo README, chỉ Chatterbox Turbo hiểu tag:

- Âm thanh: `[laugh]` `[chuckle]` `[gasp]` `[cough]` `[sigh]` `[groan]` `[sniff]` `[shush]` `[clear throat]`
- Cách đọc: `[angry]` `[crying]` `[dramatic]` `[fear]` `[happy]` `[narration]` `[sarcastic]` `[surprised]` `[whispering]` `[advertisement]`

Kịch bản viết cho ElevenLabs thường có tag khác, ví dụ `[steady]`, `[gentle]`, `[warmly]`. Hãy xoá hoặc đổi các tag đó trước khi gửi.

## 5. Cài đặt (macOS Apple Silicon)

Cần khoảng 5GB ổ đĩa cho app, Kokoro và Chatterbox Turbo (model khoảng 4.2GB).

```bash
curl -L -o Voicebox.dmg https://github.com/jamiepine/voicebox/releases/download/v0.7.3/Voicebox_0.7.3_aarch64.dmg

# Kiểm tra file tải về
echo "fac80ec5eede6af9b8fb6b22d73dad2fedca6af8efd69c8137229deec2011b7b  Voicebox.dmg" | shasum -a 256 -c

hdiutil attach Voicebox.dmg -nobrowse -mountpoint ./mnt
spctl -a -vv ./mnt/Voicebox.app   # phải thấy: accepted, Notarized Developer ID
cp -R ./mnt/Voicebox.app /Applications/
hdiutil detach ./mnt

open -a Voicebox
curl http://127.0.0.1:17493/health
```

Lần mở đầu có màn hình setup 4 bước. Bấm **Skip setup** nếu định tải model bằng script.

Hệ điều hành khác: xem trang Releases. Bản Docker phải tự build từ source.

### Nơi lưu dữ liệu

| Gì | Ở đâu |
|---|---|
| Model | `~/.cache/huggingface/hub` |
| Giọng, lịch sử, audio đã sinh | `~/Library/Application Support/sh.voicebox.app` |

## 6. Dùng qua API

Script dưới đây đã chạy thử trên máy trên. Nó chỉ cần Python 3, không cần cài thêm thư viện. Lưu thành `voicebox_client.py`, mở Voicebox, rồi chạy `python3 voicebox_client.py`.

```python
#!/usr/bin/env python3
"""Sinh một câu bằng Voicebox (Kokoro), rồi clone giọng từ file đó bằng Chatterbox Turbo."""
import json, time, urllib.request, uuid
from pathlib import Path

BASE = "http://127.0.0.1:17493"


def call(path, body=None, content_type="application/json", method=None):
    if body is not None and content_type == "application/json":
        body = json.dumps(body).encode()
    req = urllib.request.Request(BASE + path, data=body, headers={"Content-Type": content_type}, method=method)
    with urllib.request.urlopen(req, timeout=120) as res:
        data = res.read()
        return data if res.headers.get_content_type().startswith("audio/") else json.loads(data)


def ensure_model(name):
    """Tải từng model một và chờ xong."""
    def status():
        return next(m for m in call("/models/status")["models"] if m["model_name"] == name)
    if status()["downloaded"]:
        return
    call("/models/download", {"model_name": name})
    while not status()["downloaded"]:
        for task in call("/tasks/active")["downloads"]:
            if task["model_name"] == name and task["error"]:
                raise SystemExit(task["error"])
        time.sleep(5)


def find_profile(name):
    return next((p["id"] for p in call("/profiles") if p["name"] == name), None)


def preset_profile(name, voice_id):
    return find_profile(name) or call("/profiles", {
        "name": name, "language": "en", "voice_type": "preset",
        "preset_engine": "kokoro", "preset_voice_id": voice_id, "default_engine": "kokoro"})["id"]


def cloned_profile(name, wav, transcript):
    existing = find_profile(name)
    if existing:
        return existing
    pid = call("/profiles", {"name": name, "language": "en", "voice_type": "cloned",
                             "default_engine": "chatterbox_turbo"})["id"]
    mark = uuid.uuid4().hex
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="reference_text"\r\n\r\n{transcript}\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="file"; filename="ref.wav"\r\n'
            f'Content-Type: audio/wav\r\n\r\n').encode() + Path(wav).read_bytes() + f"\r\n--{mark}--\r\n".encode()
    call(f"/profiles/{pid}/samples", body, f"multipart/form-data; boundary={mark}")
    return pid


def speak(profile_id, engine, text, out):
    job = call("/generate", {"profile_id": profile_id, "engine": engine, "text": text})
    deadline = time.time() + 600
    while time.time() < deadline:
        row = call(f"/history/{job['id']}")
        if row["status"] == "completed":
            Path(out).write_bytes(call(f"/audio/{job['id']}"))
            return out
        if row["status"] == "failed":
            raise SystemExit(row["error"])
        time.sleep(2)
    raise SystemExit("Quá 10 phút, chưa sinh xong.")


if __name__ == "__main__":
    ensure_model("kokoro")
    ensure_model("chatterbox-turbo")
    line = "Good evening. Tonight we are going to write one short message together, slowly and clearly."
    ref = speak(preset_profile("example_guest", "am_michael"), "kokoro", line, "guest.wav")
    print(ref)
    clone = cloned_profile("example_clone", ref, line)
    print(speak(clone, "chatterbox_turbo", "[sigh] Please tell me the place and the time.", "clone.wav"))
```

### Chọn giọng Kokoro

```bash
curl http://127.0.0.1:17493/profiles/presets/kokoro
```

Tiền tố của `voice_id`: `af_` nữ Mỹ, `am_` nam Mỹ, `bf_` nữ Anh, `bm_` nam Anh.

### Clone giọng người thật

- Chỉ clone khi người đó đã đồng ý, nhất là khi phát hành công khai.
- Dùng đoạn mẫu rõ tiếng, một người nói, không nhạc nền. `reference_text` phải đúng lời trong file. Đợt thử dùng mẫu khoảng 5–6 giây.
- Đừng dùng audio từ dịch vụ TTS khác làm mẫu khi chưa đọc điều khoản của dịch vụ đó.

## 7. Lỗi đã gặp

| Hiện tượng | Cách xử lý | Ghi chú |
|---|---|---|
| `Unexpected result type: <class 'list'>, is_tensor=True` khi sinh giọng, hoặc `variable.set_data(tensor)` khi tải model | Tắt hẳn server rồi mở lại, sau đó chạy từng việc một | Xảy ra khi tải 4 model cùng lúc và sinh giọng song song. Nguyên nhân này là suy đoán. Sau khi khởi động lại thì hết lỗi |
| Đóng app nhưng server vẫn chạy | `lsof -ti :17493` để tìm PID, rồi `kill <PID>` | Phải tắt server thì việc khởi động lại mới có tác dụng |
| Tự kiểm tra MLX thất bại: `Unable to load kernel` (xem ở `/health`) | Chưa xử lý. Kokoro và Chatterbox vẫn chạy | Có thể là lý do Qwen clone chậm, chưa xác minh |
| `Can't reach huggingface.co` ở màn hình setup | Bấm Re-check sau. Model đã tải vẫn dùng được | Đợt thử gặp một lần, sau đó truy cập lại được |
| Máy chậm, swap cao khi nạp nhiều model | `POST /models/<tên>/unload` | |

## 8. Lưu ý khi tích hợp vào pipeline podcast

- Sinh **từng lượt thoại** rồi ghép bằng ffmpeg. Voicebox không sinh hội thoại nhiều người trong một request.
- Thêm khoảng nghỉ giữa các lượt và chuẩn hoá âm lượng.
- API không có tham số tốc độ. Muốn đọc chậm lại, dùng ffmpeg `atempo` (ví dụ `atempo=0.9`).
- Giữ nguyên tên và định dạng file đầu ra cũ thì các bước phía sau (phụ đề, render video) không phải sửa.

### Trong dự án Narron

`render_dialogue.py` mặc định vẫn dùng ElevenLabs. Muốn dùng Voicebox, mở app rồi chạy từ gốc repo:

```bash
python3 working_space/dialogue/render_dialogue.py working_space/dialogue/episodes/{ID}.txt --engine voicebox
```

- Gán giọng trong `working_space/dialogue/voicebox_voices.json`. Nhân vật mới thì thêm một dòng.
- Narron dùng giọng clone, khôi phục bằng **Import Voice** với `working_space/dialogue/profile-narron.voicebox.zip`.
- Giọng Kokoro được tạo tự động trong Voicebox ở lần chạy đầu.
- Script không ghi đè mp3 đã có. Thêm `--force` để thay, hoặc `--out` để ghi ra file khác.
- Từng lượt thoại được lưu trong `out/{ID}-voicebox-parts`. Chạy lại chỉ sinh những câu đã đổi. Muốn đọc lại một câu, xoá file của câu đó.
- Tag cảm xúc bị xoá. Narron chỉ giữ các tag Chatterbox Turbo hiểu.
- Kokoro không giả được accent riêng của từng nhân vật; khách nghe giọng Mỹ.

## 9. Chưa kiểm chứng

- Sinh trọn một tập, thời gian thực tế và độ tự nhiên khi ghép.
- Giữ giọng ổn định qua nhiều tập.
- Endpoint kiểu OpenAI `POST /v1/audio/speech`.
- Cài trên Windows, Linux, Docker.
