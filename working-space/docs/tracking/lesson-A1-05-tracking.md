# Tracking: lesson A1-05

File này ghi lại đã làm gì, theo thứ tự nào, và vì sao. Trạng thái tổng nằm ở [lesson-plan-thuc-hien.md](lesson-plan-thuc-hien.md). Thiết kế nằm ở [lesson-di-cung-podcast.md](lesson-di-cung-podcast.md).

## Bước 1. Kịch bản (2026-12-23) — xong, đã duyệt

### 1.1. Tài liệu đã đọc

| File | Dùng để |
| --- | --- |
| [lesson-plan-thuc-hien.md](lesson-plan-thuc-hien.md) | Việc phải làm ở bước 1 |
| [lesson-di-cung-podcast.md](lesson-di-cung-podcast.md) | Khung lesson (mục 5), tiêu chí (mục 6), bản nháp (mục 10) |
| [A1-05.md](../lesson_plan/beginning_to_c2/A1-05.md) | Đặc tả đã khoá, là nghiên cứu gốc |
| [scenario.md](../lesson_plan/beginning_to_c2/conversations/A1-05/scenario.md), [A1-05.txt](../dialogue/episodes/A1-05.txt) | Podcast đã thu, chỉ đọc |
| [upload.md](../chanel_management/youtube/A1-05/upload.md) của podcast | Tiêu đề và mô tả đã viết |
| [render_dialogue.py](../dialogue/render_dialogue.py) | Định dạng file lời đọc |

### 1.2. Việc đã làm

1. Viết [pair.md](../lesson/beginning_to_c2/A1-05/pair.md).
2. Viết [lesson.md](../lesson/beginning_to_c2/A1-05/lesson.md) từ bản nháp mục 10, thêm thao tác bảng cho từng lượt.
3. Sinh [A1-05-lesson.txt](../dialogue/episodes/A1-05-lesson.txt) từ bảng trong `lesson.md`.
4. Kiểm tra vòng 1: số từ, câu chung, không lộ đáp án, script đọc được file. Câu ví dụ mới được so với đặc tả bằng mắt, **chưa đối chiếu theo từng mục**.
5. Đối chiếu vòng 2 với đặc tả theo từng mục (yêu cầu của Narron), rồi sửa 3 chỗ thiếu.

### 1.3. Sửa so với bản nháp mục 10 (vòng 1)

- Bỏ "A city is not a surface", thay bằng "They are inside the city".
- Thêm "We say, they live in Helsinki" để bảng có chỗ lau **on** và viết **in**.
- "Find her shop" thành "find the way to her shop".
- Thay "ảnh tập podcast" bằng hình vẽ phấn.

### 1.4. Đối chiếu với đặc tả (vòng 2)

**Chỗ thiếu đã sửa**

| Đặc tả nói | Kịch bản thiếu | Đã sửa |
| --- | --- | --- |
| on còn dùng cho đang ở trên phương tiện công cộng | Ý chính và tổng kết chỉ nói mặt phẳng và phố | Lượt 3 và 26 thêm "or a bus" |
| Ba câu Helsinki, High Street, supermarket không thay cho nhau | Điểm on không có chỗ hay sai | Thêm lượt 13: "We don't say, our shop is at the High Street" |
| at dùng cho một điểm (`Come and sit at the table`) | Nói "a point" nhưng không chỉ ra ví dụ nào | Lượt 18 thêm "At shows the point where you sit" (đổi lại ở vòng 3, mục 1.6) |

Lưu ý ở lượt 13: đặc tả khoá câu `on the High Street`, nhưng không ghi riêng rằng `at the High Street` là sai. Câu "We don't say" lấy theo podcast đã thu và [scenario.md](../lesson_plan/beginning_to_c2/conversations/A1-05/scenario.md). Nó chỉ nói về câu này, không phải luật cho mọi tên phố.

**Có trong đặc tả, cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Mệnh lệnh (Sit down, please; Don't + động từ) | Lesson chỉ dạy trục, tối đa ba điểm (thiết kế mục 5) |
| Chỉ đường (turn right, on the left, straight ahead) | Cùng lý do. Ngoài ra `on the left` là đáp án việc giao nghe |
| Từ `hotel` | Câu của từ này là đáp án |
| `I live at 15 Craig Street` (at với địa chỉ) | Đặc tả ghi cách đọc số 15 còn mở |
| `They live in Reading` | Trùng ý với Helsinki |
| `They're at the supermarket` | Trùng ý với at school, at work |
| `He is sitting at the table` | Hiện tại tiếp diễn thuộc A1-03 |
| Biển báo, poster | Phần đọc của hàng, không thuộc trục in, on, at |
| at school và in class; on the bus và by train | Đặc tả chỉ có một nguồn hoặc không dạy `by` |
| `Not: in the table` | Một nguồn, còn mở. Lesson chỉ nói "not on top of it" |
| in với xe hơi, sông, núi; on với tầng, sông, đảo | Một nguồn, còn mở. Đặc tả không dạy |

### 1.5. Kết quả sau khi sửa

| Kiểm tra | Kết quả |
| --- | --- |
| Số lượt, số từ | 29 lượt, 454 từ sau vòng 3 (yêu cầu 400–550) |
| Ba câu chung có trong cả hai kịch bản | Đạt |
| Lời lesson không chứa `hotel`, `on the left`, `in the left` | Đạt |
| Khoảng lặng 3 giây | Sau lượt 20, 22, 24. Chưa có ký hiệu trong file txt, làm ở bước 2 |
| Thời lượng 3–5 phút | Chưa đo, đo ở bước 2 |
| Người học làm được ba câu hỏi | Chưa thử với người thật |

### 1.6. Duyệt và sửa lần cuối (vòng 3)

Narron đồng ý sửa ba chỗ rồi duyệt.

| Lượt | Vấn đề | Đã sửa |
| --- | --- | --- |
| 18 | "At shows the point where you sit" làm điểm đó thành cái ghế. Trong `at the table`, điểm là cái bàn | "The table is the point, and you are there." Dấu ghim đặt trên bàn |
| 28 | "Can you fix it?" cần `on the left`, lesson không dạy | Hỏi Linnea đổi thành từ nào. Sửa cả việc giao nghe trong `pair.md` |
| 2, 28 | Bảng viết chữ Narron không nói | Lượt 2 để trống. Lượt 28 viết `Which word is wrong?` đúng lúc nói |

Đã chốt:

- Mô tả YouTube của podcast để nguyên, dù có nêu lỗi `in the left`.
- Hai tiêu đề cùng mở bằng "in, on, at" được chấp nhận với A1-05. ID mới thì podcast mở bằng câu chuyện.

Chuyển sang bước 2: lời đọc ước tính hơn 3 phút một chút ở 150 từ/phút, nên cần đọc chậm hơn podcast.

## Bước 2. Audio (2026-12-23) — xong, đã duyệt

### 2.1. Sửa công cụ

- Dòng riêng `[pause 3]` chèn 3 giây lặng: [render_dialogue.py](../dialogue/render_dialogue.py), [voicebox_engine.py](../dialogue/voicebox_engine.py).
- Thêm `--tempo` để đọc chậm cho riêng một lần chạy (chỉ Voicebox).
- Thêm [align_words.py](../animation/common/align_words.py), lấy thời điểm từng từ (model `small.en`, cần `faster-whisper`, đang cài ở `animation/common/.tools`).
- Kiểm tra: [test_render_pause.py](../dialogue/test_render_pause.py) đạt. 20 kịch bản podcast, mỗi bản đọc với 2 bảng giọng, cho kết quả như code cũ. Đường ElevenLabs chỉ thử phần ghép bằng file âm thanh giả, **chưa gọi API thật**.

### 2.2. Lệnh đã chạy (từ `working_space/`)

```bash
python3 dialogue/render_dialogue.py dialogue/episodes/A1-05-lesson.txt --engine voicebox --tempo 0.85 --force
ffmpeg -i dialogue/out/A1-05-lesson.mp3 -ar 16000 -ac 1 /tmp/lesson16k.wav
PYTHONPATH=animation/common/.tools python3 animation/common/align_words.py \
  dialogue/episodes/A1-05-lesson.txt /tmp/lesson16k.wav animation/A1-05-lesson/words.json
```

### 2.3. Chọn tốc độ

Ở tempo 1,0 bài dài 2:51, ngắn hơn mốc 3–5 phút. Ở 0,85 bài dài 3:20, khoảng 159 từ/phút khi đang nói và 137 từ/phút tính cả khoảng lặng.

### 2.4. Câu đọc sai đã thu lại

Máy chép lại cả 29 đoạn để so với kịch bản. Bốn đoạn sai: lượt 13 ("didn't" thay cho "don't"), lượt 16 ("That" thay cho "At"), lượt 20 ("Helsinki" méo), lượt 27 ("And mum"). Đã thu lại đến khi máy nghe đúng.

Các đoạn tốt nằm ở `dialogue/out/A1-05-lesson-voicebox-parts/`, không theo git. Xoá thư mục này rồi thu lại thì có thể sai ở chỗ khác, phải kiểm lại.

### 2.5. Thời điểm từng từ

`words.json` có 454 từ, 449 từ khớp với máy nghe. 5 từ còn lại (tên "Narron", và "I am" ở lượt 4, 5) có thời điểm ước lượng, kiểm lại ở bước 3.

**Sửa sau khi review:** máy nghe hay đặt đầu từ vào quãng lặng trước nó, nên phấn sẽ viết trước lời. [align_words.py](../animation/common/align_words.py) giờ tìm các quãng lặng từ 0,2 giây trong audio và dời từ đứng sau về đúng lúc tiếng bắt đầu.

| Kiểm tra | Trước | Sau |
| --- | --- | --- |
| Từ bắt đầu trong quãng lặng | 38 | 0 |
| Lượt 4, "I" | 27,26 | 27,88 |
| Lượt 29, "See" | 198,04 | 198,49 |

Test: [test_align_words.py](../animation/common/test_align_words.py), 7 test đạt. Thu lại lượt nào thì chạy lại lệnh ở mục 2.2.

### 2.6. Review (2026-12-23)

Claude không nghe được audio, nên đo file và cho hai mô hình `whisper-large-v3-turbo` (cả bài) và `whisper-large-v3` (8 lượt đáng nghi) chép lại.

| Kiểm tra | Kết quả |
| --- | --- |
| Lời đọc | Không thiếu câu nào. Bốn lượt thu lại đều đúng. Chỉ "Narron", "Linnea" (lượt 27) và "I am" bị chép lệch |
| Thời lượng | 3:20 |
| Tốc độ khi đang nói | 159 từ/phút. Narron trong podcast khoảng 200, đo theo `cues.json` |
| Ba khoảng lặng | 3,1–3,2 giây |
| Âm lượng | -18,2 LUFS, đỉnh -1,7 dB. Podcast -19,0 LUFS |
| Cao độ giọng (trung vị) | 128 Hz, podcast 138 Hz. Không cho biết hai giọng có giống nhau không, phải nghe |
| Thời điểm từng từ | Có từ sớm tới 0,6 giây. Đã sửa, xem mục 2.5 |

**Có cần thu lại audio không:** hiện tại không. Lỗi thời điểm nằm ở `words.json`, file mp3 không đổi. Narron đã nghe và duyệt, xem mục 2.7.

**Thu lại một lượt:** xoá file wav của lượt đó trong `A1-05-lesson-voicebox-parts/` (số đầu tên file là số lượt), rồi chạy cả ba lệnh ở mục 2.2. Các lượt khác được dùng lại.

### 2.7. Narron duyệt (2026-12-23)

Narron nghe và thấy ổn. Giữ bản thu Voicebox ở tempo 0,85, không thu lại lượt nào. Chuyển sang bước 3.

## Bước 3. Bảng phấn và đoạn thử (2026-12-23) — xong

### 3.1. Đã làm

| Phần | File |
| --- | --- |
| Động cơ phấn chép từ lemo-opuscar `439b98a` (chỉ code MIT, không chép file `.md` của thư viện) | [chalk/lemo/](../animation/chalk/lemo/), [PIN.json](../animation/chalk/PIN.json) |
| Font EMS Delight (OFL) | [chalk/fonts/](../animation/chalk/fonts/) |
| Trang vẽ dùng chung: viết theo từng từ, vẽ, lau, để trống, hai bố cục | [board.js](../animation/chalk/page/board.js) |
| Bộ hình | [figures.js](../animation/chalk/page/figures.js) |
| Xuất ảnh tĩnh và đoạn video | [render.mjs](../animation/chalk/render.mjs) |
| Dữ liệu bảng của A1-05, đủ 29 lượt | [board.json](../animation/A1-05-lesson/board.json) |

Chỉ lấy khung gỗ và mặt bảng. Bỏ chữ Hán, ô kẻ, bảng trượt, khay phấn, đồng hồ và lớp hậu kỳ WebGL.

### 3.2. Lệnh (từ `working_space/`)

```bash
(cd animation/chalk && npm install)
node animation/chalk/render.mjs animation/A1-05-lesson stills vertical 23.8,51.5
node animation/chalk/render.mjs animation/A1-05-lesson stills landscape 23.8,51.5
node animation/chalk/render.mjs animation/A1-05-lesson clip vertical 34.9 56.2
```

Kết quả nằm ở `animation/A1-05-lesson/out/`, không theo git.

### 3.3. Kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Từ viết trước khi được nói (so với `words.json`) | 0 |
| Chữ viết xong trễ nhất so với lúc nói xong | 0,33 giây |
| Chữ trên bảng không có trong lời | "1.", "2.", "3.", "A1-05" |
| Chồng chữ, chồng hình | Đã sửa. Quét cả bài 4 giây một khung, hai khung hình, không thấy |
| Đoạn thử | 1080×1920, 30 fps, 21,3 giây (giây 34,9–56,2, lượt 6–9) |
| Đọc rõ trên điện thoại, chữ khớp lời khi nghe | **Chưa kiểm**, Claude không xem được trên điện thoại và không nghe được |

### 3.4. Lỗi gặp khi xem ảnh và đã sửa

- Chữ `in` trên cùng của khung ngang chạm khung gỗ.
- Câu ví dụ khung dọc còn nhỏ. Tăng cỡ, và không để một từ rơi một mình xuống dòng cuối.
- Cảnh cuối: câu hỏi, ba từ và "Podcast A1-05" chồng nhau. Cho vị trí riêng.
- Cảnh trường: dấu ghim và "I'm at work" đè lên hình.
- Hình cửa hàng có cửa sổ chồng cửa. Chân người ngồi lẫn vào chân ghế.
- Nét gạch câu sai quá mờ.
- Đầu lượt 27 bảng trống khoảng 5 giây. Vẽ xe buýt sớm hơn.

### 3.5. Còn chờ Narron

- Xem `animation/A1-05-lesson/out/A1-05-lesson.vertical.clip.mp4` trên điện thoại.
- Xem `stills-vertical.jpg` và `stills-landscape.jpg` cùng thư mục.

### 3.6. Narron duyệt lượt 1 (2026-12-23)

- Narron hài lòng với đoạn thử.
- Góp ý: màu bảng quá tối, có cảm giác hơi "creepy". Muốn tươi sáng hơn.
- Nguyên nhân: nền `#0f1c15` gần như đen, mảng loang tối, khung nâu sẫm.
- Đã sửa: tách màu thành theme trong `page/board.js` (`dark`, `green`, `teal`, `blue`), thử bằng `THEME=green node animation/chalk/render.mjs …`.
- Kiểm: xuất cùng hai cảnh cho 4 theme vào `animation/A1-05-lesson/out/themes-vertical.jpg`. Chữ trắng và vàng đọc được trên cả 4 (xem trên máy, chưa xem trên điện thoại).
- Còn chờ: Narron chọn màu. Sau đó đặt làm mặc định và xuất lại clip cùng ảnh tĩnh hai khung.

### 3.7. Chọn màu xanh lá và xuất lại (2026-12-23)

- Narron chọn xanh lá. `green` là mặc định trong `page/board.js`.
- Xuất lại: 8 ảnh mỗi khung, `stills-vertical.jpg`, `stills-landscape.jpg`, đoạn thử dọc 34,9–56,2 giây.
- Kiểm: `early 0`, trễ nhiều nhất 0,33 giây; đoạn thử 1080×1920, hình và tiếng đều 21,3 giây. Xem hai tờ ảnh và 8 khung lấy từ đoạn thử: chữ đọc được, nét gạch và lau `on` còn thấy rõ.
- Chưa kiểm: xem bản màu mới trên điện thoại.

### 3.8. Thêm tiếng phấn (2026-12-23) — Narron duyệt

- Narron muốn nghe tiếng sột soạt nhỏ khi viết bảng.
- `animation/chalk/sfx/`: hai bản ghi phấn thật, CC0, từ Wikimedia Commons (`CREDITS.md`).
- `animation/chalk/sfx.mjs`: cắt bản ghi thành 109 đoạn ngắn, bỏ đoạn rít. Mỗi nét trên bảng có một tiếng sột soạt dài đúng bằng nét đó. Mỗi lần lau có tiếng quét nhẹ (tổng hợp).
- `render.mjs clip` tự tạo `out/A1-05-lesson.chalk.wav` và trộn dưới giọng. Chỉnh độ to bằng `CHALK_DB` (mặc định -36).
- Kiểm: tiếng phấn đỉnh -17 dB, giọng trung bình -18 dB; đoạn thử đỉnh -1,8 dB (không vỡ tiếng), hình và tiếng đều 21,3 giây.
- Chưa kiểm: nghe bằng tai (độ to, có giống phấn không).

## Bước 4. Video lesson hoàn chỉnh (2026-12-23) — xong

### 4.1. Đã làm

| Phần | File |
| --- | --- |
| Video dọc (bản chính) | `animation/A1-05-lesson/A1-05-lesson.vertical.mp4` |
| Video ngang | `animation/A1-05-lesson/A1-05-lesson.mp4` |
| Phụ đề 76 câu | `A1-05-lesson.en.srt` |

- Phụ đề tiếng Anh vẽ ngay trong `page/board.js`. Câu nào hơn 60% số từ đang có trên bảng thì ẩn. Bản dọc kết thúc ở y = 1480.
- Hình và chữ phấn dời lên trên vùng phụ đề, một số hình nhỏ hơn trước.
- `render.mjs` thêm `full` (4 đoạn chạy song song rồi ghép) và `srt`.

### 4.2. Lệnh (từ `working_space/`)

```bash
node animation/chalk/render.mjs animation/A1-05-lesson full vertical
node animation/chalk/render.mjs animation/A1-05-lesson full landscape
node animation/chalk/render.mjs animation/A1-05-lesson srt
```

### 4.3. Kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Thời lượng | audio 199,98 giây, hai video 200,00 giây |
| Nét cuối | xong ở 199,54 giây |
| Phấn so với lời | `early 0`, trễ nhiều nhất 0,33 giây |
| Phụ đề đè chữ phấn | không có, ở cả hai khung (render tự kiểm) |
| Hai bản cùng nội dung | cùng `board.json`; xem ảnh mỗi 5 giây của cả hai |
| Thời gian render | khoảng 95–100 giây mỗi khung, 4 luồng |

Chưa kiểm: xem và nghe trọn video, xem trên điện thoại, người học A1 xem thử.

### 4.4. Lỗi gặp và đã sửa

- Phụ đề đè lên hình ở khoảng 20 cảnh. Dời và thu hình.
- Sau khi dời, tờ giấy chạm chữ `Podcast A1-05` ở cảnh cuối khung dọc. Kiểm phụ đề không bắt được lỗi này, phải xem ảnh.

### 4.5. Narron duyệt (2026-12-23)

- Narron thấy ổn, không yêu cầu sửa video hay phụ đề.
- Chưa có người học A1 xem thử và làm ba câu hỏi (plan khuyên, không bắt buộc).

## Bước 5. Thumbnail và mô tả (2026-12-23) — đã duyệt, chờ đăng

### 5.1. Đã làm

| Phần | File |
| --- | --- |
| Thumbnail ngang, dọc | `chanel_management/youtube/A1-05-lesson/wide.jpg`, `short.jpg` |
| Tiêu đề, mô tả YouTube (Anh, Việt) | `youtube/A1-05-lesson/upload.md` |
| Caption TikTok | `tiktok/A1-05-lesson/caption.md` |
| Bài Facebook | `facebook/A1-05-lesson/post.md` |
| Vẽ thumbnail | `animation/chalk/thumb.mjs`, `page/thumb.js`, chữ lấy từ `A1-05-lesson/thumb.json` |

Lệnh (từ `working_space/`): `node animation/chalk/thumb.mjs animation/A1-05-lesson`

### 5.2. Khác với skill `narron-thumbnail`

Skill viết cho podcast, nên lesson làm khác ở các điểm:

- Thư mục riêng `A1-05-lesson/`, không đè bộ podcast.
- Ảnh là bảng phấn, không có Narron đứng.
- Phần ba của tiêu đề là `Narron English Lesson`, không phải `Narron English Podcast`.
- Không nêu nước và giọng vì lesson không có khách.
- Bỏ `A1` trong tiêu đề nháp ở `pair.md`, theo luật kênh không gắn cấp độ.
- Ảnh là JPG khoảng 1 MB (PNG nặng 6–7 MB, quá mức 2 MB khi đăng từ điện thoại).

### 5.3. Kiểm tra

- Xem hai ảnh, đặt cạnh thumbnail podcast: phân biệt được.
- Tiêu đề Anh và Việt đều không quá 100 ký tự. Mô tả không nói đáp án của podcast.
- URL chép từ `social_link.md`. Chưa có link video nên không thêm.

### 5.4. Lỗi gặp và đã sửa

- Dòng "Which one do you say?" tràn khung ở cả ngang và dọc. Cho chữ tự co theo bề ngang.
- Ảnh dọc: chấm chữ i chạm nhãn LESSON.

### 5.5. Còn chờ Narron

- Đăng riêng tư, gửi link, điền link qua lại, rồi công khai. Podcast A1-05 cũng chưa có `link.md`.

### 5.6. Narron duyệt (2026-12-23)

- Narron duyệt thumbnail và phần chữ ngay lượt đầu, không yêu cầu sửa.

## Bước 6. Quy tắc lesson và script kiểm tra (2026-12-23) — xong, đã duyệt

### 6.1. Đã làm

| Phần | File |
| --- | --- |
| Hợp đồng lesson, gồm khung NS | `_bmad-output/specs/spec-lesson-video/SPEC.md` |
| Trạng thái hai bên, kiểm liên kết | `working_space/lesson/pair_status.py` |
| Test (10) | `working_space/lesson/test_pair_status.py` |
| Mã băm đầu vào của lesson A1-05 | `working_space/lesson/beginning_to_c2/A1-05/stamps.json` |
| Câu kết "today's episode" | SPEC podcast và `rules/narron.md` |
| Lệnh và đường dẫn mới | `AGENTS.md` |

### 6.2. Kiểm tra

- `python3 -m unittest working_space/lesson/test_pair_status.py`: 10/10 qua.
- `pair_status.py --all`: so trạng thái podcast của 19 ID với một vòng lặp shell đếm file riêng, khớp cả 19. Lesson chỉ A1-05 có, đúng với file thật.
- A1-05: đủ bốn khâu hai bên, liên kết đạt.

### 6.3. Giới hạn

- Script không kiểm được "hai bên không dạy trái nhau" và "lesson không kể kết chuyện". Hai việc này thuộc review.
- "Đã cũ" chỉ phát hiện ở khâu đã `record`. Podcast làm trước đây không có mã băm nên coi là "có".
- Lesson đăng dùng `wide.jpg`, khác bảng ở thiết kế ghi `wide.png`.
- Khung NS trong SPEC chưa được làm thử.

### 6.4. Review (2026-12-23) — đã sửa hết, xem 6.5

Đã kiểm: đọc hết phần thay đổi, chạy lại 10 test (đạt), chạy `--all` (19 ID), rồi thử thêm các tình huống test chưa có trên cây thư mục giả. Bảng dưới là kết quả trước khi sửa.

| # | Mức | Tình huống đã thử | Script báo | Nên là |
| --- | --- | --- | --- | --- |
| 1 | Cần sửa | Đáp án trong `pair.md` thiếu dấu `"…"`, lesson nói lộ đáp án | `liên kết đạt` | Báo lỗi: chưa kiểm được lộ đáp án |
| 2 | Cần sửa | `words.json` đổi sau khi render, hoặc bị mất | video `có`, audio `có` | video `đã cũ`; audio `làm dở` khi thiếu file |
| 3 | Cần sửa | Gọi `A1-05 B9-99`, một ID sai | Không in ID nào, chỉ báo lỗi | Vẫn in A1-05, báo lỗi riêng cho B9-99 |
| 4 | Cần sửa | A1-05 chưa có `link.md` ở cả hai bên | `đăng có`, không nhắc link (chỉ có trong `--json`) | Thêm một dòng link YouTube của từng bên |
| 5 | Nhỏ | File mp3 rỗng | audio `có` | Coi như thiếu |
| 6 | Nhỏ | Ba dòng `[pause 3]` dồn ở cuối file | `đạt` | Ít nhất không để dòng nghỉ liền nhau hoặc ở cuối |

Phần chữ:

- SPEC lesson chưa ghi thứ tự viết (file cặp, podcast, lesson), và chưa ghi trường hợp lesson có trước thì podcast mới phải chứa câu chung và chi tiết đã giao nghe. Cả hai mới chỉ có ở tài liệu thiết kế mục 3.2 và 4.
- `AGENTS.md` ghi `[pause 3]` ở dòng nói về podcast. Nên chuyển sang dòng nói về lesson.
- Không còn chỗ nào trong skill hay rules dạy nói "today's lesson".

### 6.5. Sửa sau review và duyệt (2026-12-23)

Narron đồng ý sửa hết rồi đánh dấu xong.

| # | Đã sửa |
| --- | --- |
| 1 | Đáp án thiếu dấu `"…"` thì liên kết báo lỗi |
| 2 | Khâu audio của lesson cần cả mp3 và `words.json`. `words.json` là đầu vào của video. Đã `record` lại video A1-05 (`words.json` có trước hai video) |
| 3 | ID sai báo lỗi riêng, các ID khác vẫn in. Mã thoát là 2 khi có ID lỗi |
| 4 | Thêm dòng `link YouTube podcast … · lesson …` |
| 5 | File rỗng tính là thiếu |
| 6 | `[pause]` chỉ được đếm khi nằm giữa hai lượt nói |
| Chữ | SPEC lesson thêm thứ tự viết và hai trường hợp một bên có trước. `[pause 3]` trong `AGENTS.md` chuyển sang dòng lesson |

Kiểm tra: 17/17 test đạt (thêm 7). `--all` vẫn đủ 19 ID, không ID nào lỗi, làm dở hay đã cũ. A1-05 đủ bốn khâu, liên kết đạt, link YouTube cả hai bên chưa có.

## Bước 7. Sửa bốn skill (2026-12-23) — xong, đã duyệt

### 7.1. Đã làm

| Phần | File |
| --- | --- |
| Mục `Two sides` trong `SKILL.md`, quy tắc lesson trong `references/lesson.md` | `narron-episode`, `review-narron-episode`, `narron-video`, `narron-thumbnail` (ba bản sao) |
| Lệnh `plan`, `snapshot`, `verify` | `lesson/pair_status.py` |
| Tiêu đề podcast mới mở bằng câu chuyện | `narron-thumbnail` |

Ngoài plan: thêm ba lệnh vào script để skill không tự suy luận bên nào làm, và có cách chứng minh bên đã có không đổi.

### 7.2. Kiểm tra

- 20/20 test đạt. Bốn trường hợp ở mục 3.2 được thử trên cây thư mục giả: `plan` chọn đúng bên, `verify` không thấy file cũ nào đổi, và báo lỗi khi cố ý sửa file podcast.
- `plan A1-05` ở cả bốn khâu: bỏ qua cả hai. `plan A1-02 write`: chỉ viết lesson.
- Lệnh xuất ảnh mỗi 5 giây trong hướng dẫn chạy được trên A1-05 (40 ảnh); 24 file cũ không đổi.
- `SKILL.md` và `references/lesson.md` của ba bản sao giống nhau.

### 7.3. Chưa kiểm

- Chưa có model nào chạy các skill mới. Test trên chỉ thử script, không thử việc model có làm theo skill hay không.
- Phần khung NS và việc thêm hình mới vào `figures.js` chưa thử.
- Thumbnail lesson cần đúng ba từ khoá; bài không có ba từ thì skill hỏi lại.

### 7.4. Lệch có sẵn, không đụng tới

`.agents/skills/review-narron-episode/references/how-to-judge.md` có một đoạn (về cái kết có dấu hiệu thấy được) mà `skills/` và `.claude/` không có.

### 7.5. Review (2026-12-23) — đã sửa hết, xem 7.6

Đã kiểm: đọc hết phần thay đổi, chạy lại 20 test (đạt), so ba bản sao của skill, đối chiếu hướng dẫn bảng phấn với `board.js`, `render.mjs`, `thumb.mjs`, và thử `plan`, `verify` trên cây thư mục giả. Chưa cho model chạy skill.

Đạt: `plan` chọn đúng bên trên A1-05, A1-02, NS-02, A1-09. Các thao tác trong `board.json`, lệnh `stills`, `clip`, `full`, `srt` được mô tả đúng với code. `SKILL.md` và `references/lesson.md` giống nhau ở ba bản.

| # | Mức | Vấn đề | Nên là |
| --- | --- | --- | --- |
| 1 | Cần sửa | Thu xong mp3 nhưng chưa có `words.json` thì `plan … video` báo "chưa làm được, cần audio". `SKILL.md` bảo dừng, còn `references/lesson.md` bảo tạo `words.json`. Mọi lesson mới đều gặp | Có mp3 thì khâu video được đi tiếp: tạo `words.json`, rồi dựng |
| 2 | Cần sửa | Lesson có trước, podcast chưa có: cách viết podcast theo câu chung nằm trong `references/lesson.md`, nhưng `narron-episode` chỉ đọc file đó khi phải viết lesson | Đọc phần file cặp mỗi khi viết một trong hai bên |
| 3 | Cần sửa | Kịch bản sửa sau khi thu, video chưa có: `plan … video` báo "sẽ dựng", không nhắc audio đã cũ | Dừng bên đó và báo audio đã cũ |
| 4 | Cần sửa | Không skill nào yêu cầu cho máy chép lại audio và Narron nghe duyệt, dù SPEC CAP-5 bắt buộc và A1-05 đã sai 4 trong 29 lượt | Thêm vào đầu `narron-video/references/lesson.md`, trước khi dựng bảng |
| 5 | Cần sửa | `snapshot` bỏ qua `pair.md`, `link.md`, `subs.vi.json`, `thumb.json`, `cues.json`. Đổi cả năm file, `verify` vẫn báo "không đổi". Dùng nhầm bản chụp của ID khác cũng không báo | Chụp mọi file dữ liệu của hai bên, lưu ID trong bản chụp |
| 6 | Cần sửa | Quy tắc tiêu đề podcast trong file cặp không nhắc giọng. `narron-thumbnail` lấy tiêu đề từ đó, nhưng coi tiêu đề thiếu giọng là hỏng | Ghi yêu cầu nêu giọng vào phần `## Tiêu đề` |
| 7 | Nhỏ | Review lesson NS vẫn hỏi "ba câu hỏi" và không kiểm mức khẳng định (SPEC CAP-4) | Thêm tiêu chí riêng cho NS |
| 8 | Nhỏ | Podcast thiếu một mp4 thì lệnh `both` render đè cả file đang có | Dùng `landscape` hoặc `portrait` |
| 9 | Nhỏ | `--redo … video` khi mất mp3 vẫn báo "làm lại" | Báo thiếu audio |
| 10 | Nhỏ | Phần điền link giả định cả hai video vừa tải lên riêng tư. Khi làm bù, podcast đã công khai | Thêm trường hợp này: dán lại mô tả podcast trên YouTube |
| 11 | Nhỏ | Thêm slot hay hình cho bài mới có thể vô tình đổi slot của A1-05 | Ghi rõ: chỉ thêm, không đổi cái đang có |

### 7.6. Sửa sau review và duyệt (2026-12-23)

Narron đồng ý sửa hết rồi đánh dấu xong.

| # | Đã sửa |
| --- | --- |
| 1 | Có mp3 mà chỉ thiếu `words.json` thì `plan … video` báo "sẽ dựng (tạo words.json trước)" |
| 2 | `narron-episode` đọc phần file cặp khi viết bất kỳ bên nào. `SKILL.md` ghi rõ: lesson có trước thì chuyện phải chứa câu chung và chi tiết đã giao nghe |
| 3 | Khâu trước đã cũ thì khâu sau dừng, và hỏi Narron làm lại hay vẫn dùng |
| 4 | `narron-video/references/lesson.md` có mục 1 mới: so lời máy nghe với kịch bản, thu lại lượt sai, Narron nghe duyệt rồi mới `record`. Chỉ bỏ qua khi `stamps.json` đã có `lesson.audio` |
| 5 | `snapshot` chụp thêm file cặp, link và mọi file dữ liệu ở thư mục của hai bên (không gồm thư mục con như `out/`, `sprites/`), và lưu ID. `verify` nhầm ID thì báo lỗi |
| 6 | Tiêu đề podcast trong file cặp phải nêu giọng |
| 7 | Review NS có tiêu chí riêng: các bước, câu mẫu, hai lượt làm theo, mức khẳng định |
| 8 | Podcast thiếu một mp4 thì chỉ render khung đó |
| 9 | `--redo` khi thiếu khâu trước thì báo dừng |
| 10 | Podcast đã công khai thì Narron dán lại mô tả trong YouTube Studio |
| 11 | Hình và slot dùng chung: chỉ thêm, không đổi cái đang có |
| Thêm | `apply-listener-review` và `apply-self-review` kiểm lại liên kết khi ID có `pair.md` |

Kiểm tra: 24/24 test đạt (thêm 4). `--all` đủ 19 ID, không ID nào lỗi, làm dở hay đã cũ. Bước kiểm audio thử trên bản thu A1-05 với kịch bản cố ý đổi hai chỗ "don't" thành "didn't": máy báo đúng cả hai. Với kịch bản thật, `words.json` tạo lại giống hệt bản đang dùng.

Chưa kiểm: chưa có model nào chạy các skill, việc này ở bước 8. Đoạn lệch có sẵn trong `how-to-judge.md` (mục 7.4) vẫn để nguyên.

## Bước 8 và 9 gộp một lần chạy (2026-12-23) — đang chạy

### 8.1. Review giữa chừng (19:27, commit `532c25a`)

Đã kiểm: đọc lời của 19 lesson mới (18 ID cũ và A2-02), chạy `pair_status.py --all`, so `words.json` với kịch bản, xem video NS-02 mỗi 10 giây ở cả hai khung, đọc phần skill mà lần chạy này đã sửa. Chưa kiểm: nghe audio, podcast A2-02, đối chiếu từng mục của 19 bài với đặc tả. Chỉ đọc, không sửa file nào của lần chạy.

| Khâu | Tình trạng |
| --- | --- |
| Kịch bản | 19/19 có, liên kết đạt, Narron chưa duyệt |
| Audio | 18/19 có mp3 (thiếu NS-05). Đang thu lại các lượt sai. Chưa bài nào `record`, tức chưa bài nào được duyệt |
| Kịch bản đổi sau khi lấy `words.json` | A1-03, A1-04, A1-08, A1-09, A1-11, A1-12, A2-01. Phải lấy lại mốc từ |
| Video | Chỉ NS-02, và đã cũ vì audio vừa thu lại |

**Kịch bản cần sửa**

| Bài, lượt | Vấn đề | Đề xuất |
| --- | --- | --- |
| NS-04, 14 | "three days in a row is better than once a day" so hai thứ không cùng loại, người nghe không hiểu | "The writer's example is the same text, three days in a row." |
| A1-04, 18 | "So in the word there's, it means there is": không rõ "it" là gì | "In there's, apostrophe s means there is. In Lotte's bag, apostrophe s shows that the bag belongs to Lotte." |
| A1-12, 15 | Nói "Better compares two sides" nhưng ví dụ "I am better at writing" chỉ có một bên | Dùng câu có than mà đặc tả đã in: "He is a better player than Ronaldo." |
| A1-03, 11 | "One thing is happening, or many people are doing something. The form tells us it is happening." không dạy gì | "It can be one person or many people. We still use am, is, or are, and then ing." |
| NS-03, 14–18 | Năm lượt kể ba người bất đồng về độ trễ, làm loãng ba bước | Rút còn một hoặc hai lượt, giữ tối thiểu 400 từ |
| NS-01, 22–25 | Bài gọi là shadowing nhưng người xem nói **sau** Narron. NS-02 dạy nói cùng lúc, NS-03 nói lặp lại sau là cách khác | Nói rõ: "Here, you say it after me." |
| NS-05, NS-06 | Là bài đọc nghiên cứu, nhiều từ khó (comprehensibility, intelligibility, accentedness), không phải cách luyện để làm mẫu | Tạm hoãn, Narron quyết định |

**Video NS-02**

- Bảng trống khi Narron đang nói, ở khoảng giây 95 và 155.
- Hình nhỏ, nửa dưới bảng dọc gần như trống. Trang giấy và cái cửa ở cuối không cho biết đây là lời mời sang podcast.
- "tone accent" viết liền nhau, đọc như một cụm từ sai.

**Lỗi quy trình**

- `pair_status.py` báo audio "có" cho 7 bài có `words.json` lệch kịch bản, vì chưa `record` nên không biết là cũ. Nên so chữ trong `words.json` với file txt.
- Lần chạy này làm cả 19 kịch bản và gần hết audio trước điểm duyệt đầu tiên.

### 8.2. Review sau khi chạy xong (2026-12-24, commit `4d2d86c`)

Đã kiểm: `pair_status.py --all`, 24/24 test, so `words.json` với kịch bản của 19 bài có audio, cho Whisper small nghe lại cả 19 mp3, cho Whisper lớn qua Voicebox nghe lại từng lượt nghi ngờ, so tiếng trong video NS-02 với mp3, xem video dọc NS-02 mỗi 8 giây, đọc hết podcast A2-02. Chưa kiểm: người nghe thật, audio podcast A2-02, đối chiếu từng mục của các bài với đặc tả.

| Khâu | Kết quả |
| --- | --- |
| Kịch bản | Đủ 19 bài mới. Các lượt nêu ở mục 8.1 **chưa sửa lượt nào**. A1-12 chỉ đổi lượt 5 |
| Audio | 18 bài mới có mp3, NS-05 chưa thu. `words.json` khớp chữ ở mọi bài (7 bài lệch ở 8.1 đã hết) |
| Video | Chỉ NS-02. Audio đã trở về đúng bản dùng trong video, nên video không còn cũ. Lỗi bảng ở 8.1 vẫn còn |
| Podcast A2-02 | Kịch bản đọc xuôi, giờ giấc khớp nhau. Audio 10:56, thu bằng Voicebox |

**Lượt cả hai model đều nghe sai: cần người nghe, có thể phải thu lại**

| Bài, lượt | Giây | Kịch bản | Máy nghe thành |
| --- | --- | --- | --- |
| A1-07, 23 | 2:40 | "Could." (đáp án) | mất chữ / "Good" |
| A1-07, 25 | 2:51 | "Could I use your phone?" (đáp án) | "Would I use" |
| A2-02, 24 | 2:52 | "Will." (đáp án) | "Well" |
| A2-02, 4 | 0:26 | "First, going to." | "go into" |
| A1-02, 20 | 2:38 | "The s is already in does" | "The yes" |
| A1-10, 17 | 2:02 | "With she, start with is" | "Will she" / "Would she" |

Nhẹ hơn: A1-03 lượt 24 (am), A1-04 lượt 23 (moves), A1-07 lượt 11 (tells), A1-09 lượt 13 (Did), A2-02 lượt 12 (gets). Tên riêng và chữ đồng âm (are/r, see/c, to/two) không tính là lỗi.

### 8.3. Sửa sau review, và bài mẫu A1-02 (2026-12-24)

Narron quyết định: tạm hoãn NS-05 và NS-06. Sửa lời, thu lại, dựng mẫu A1-02 rồi dừng chờ duyệt.

**Lời đã sửa** (cả `lesson.md` và txt)

| Bài, lượt | Câu mới |
| --- | --- |
| A1-02, 20 | Does already has the s, so we say play, not plays. |
| A1-03, 11 | It can be one person or many people. We still use am, is, or are, and then ing. |
| A1-04, 18 | The word there's means there is. But in Lotte's bag, apostrophe s shows that the bag belongs to Lotte. |
| A1-07, 23 và 25 | Thêm "The word is could." trước câu đáp án |
| A1-10, 17 | To ask about her, start with is. |
| A1-12, 15 | He is a better player than Ronaldo. (thay "I am better at writing") |
| A2-02, 4 và 24 | First, the words going to. / The word is will. |
| NS-01, 22 | Thêm "Here, you say it after me." |
| NS-03, 14–18 | Năm lượt về độ trễ còn ba. Thêm một lần làm theo (lượt 24, 25) và hai câu ngắn ở lượt 8 để đủ từ. Vẫn 31 lượt, 402 từ |
| NS-04, 14 | The writer says to use the same text for three days in a row. |

**Audio:** thu lại 15 lượt, các lượt khác dùng lại. Model lớn nghe đúng cả 15, trừ tên Lotte, Anna, chữ "there's" ở A1-04 lượt 18 và "turn" ở NS-01 lượt 22 (model nhỏ nghe đúng). `words.json` của 10 bài lấy lại, khớp chữ.

**Bảng A1-02:** hai khung, ảnh mỗi 5 giây, đoạn thử dọc 100,8–123 giây. Không viết sớm, phụ đề không đè chữ. Hai chữ viết trễ hơn mức 0,35 giây: "football." 0,40 và "Saturdays?" 0,47. Bảng có thêm vài chữ ngoài cột Bảng để không bị trống (why, one thing, questions, real life), đều là chữ có trong lời. Chưa xuất video đầy đủ, chưa `record` audio: chờ Narron duyệt.

**Phần dùng chung đã thêm:** các slot lớn hơn trong `board.js`, chỗ trống rộng hơn (`____`), hình `woman` và `weekend_marks`. Ảnh A1-05 và NS-02 vẽ lại giống hệt ảnh cũ.

## Bài học cho workflow

Dùng khi viết lại skill ở bước 6 và 7. Mỗi lần review thì thêm vào đây.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Bước 1 | Đối chiếu từng mục với đặc tả. So bằng mắt đã sót 3 chỗ | `narron-episode` |
| Bước 1 | Lời giải thích phải khớp với hình. "The point where you sit" chỉ cái ghế, trong khi điểm là cái bàn | `narron-episode`, `review-narron-episode` |
| Bước 1 | Việc giao nghe chỉ hỏi điều lesson đã dạy, hoặc điều nghe được trong podcast | `review-narron-episode` |
| Bước 1 | Bảng chỉ viết chữ Narron nói, trừ phần tổng kết | `narron-episode`, `review-narron-episode` |
| Bước 1 | So bằng máy: `lesson.md` khớp file txt, đủ câu chung, không lộ đáp án | `review-narron-episode` |
| Bước 2 | Lesson dùng `--tempo 0.85` và `[pause 3]` sau mỗi câu hỏi | `narron-episode` và lệnh thu |
| Bước 2 | Sau khi thu, cho máy chép lại từng lượt và so với kịch bản. Bốn trong 29 lượt đã sai | Bước thu audio |
| Bước 2 | Sai lượt nào chỉ thu lại lượt đó, rồi lấy lại `words.json` | Bước thu audio |
| Bước 2 | Không từ nào được bắt đầu trong quãng lặng. `align_words.py` đã tự xử lý | `narron-video` |
| Bước 2 | Máy không kết luận được về giọng, tên riêng và "I am" / "I'm". Phải có người nghe | Điểm duyệt audio |
| Bước 3 | Mỗi ID chỉ cần `board.json`, mốc thời gian ghi theo "lượt:từ". Render báo lỗi nếu lau mất nét đang viết hoặc không tìm thấy từ mốc | `narron-video` |
| Bước 3 | Ảnh tĩnh chọn tay không đủ. Phải quét cả bài vài giây một khung, cả hai khung hình, mới thấy chỗ chồng chữ và bảng trống | `narron-video` |
| Bước 3 | Cảnh nhiều thành phần (cuối bài, hai câu một lúc) cần vị trí riêng cho từng khung | `narron-video` |
| Bước 3 | Màu bảng gần đen bị thấy u ám. Chọn màu bảng bằng ảnh so sánh ngay ở lần xuất ảnh tĩnh đầu tiên | `narron-video` |
| Bước 3 | Narron muốn có tiếng phấn ngay từ đoạn thử. Đoạn thử đầu tiên nên có cả tiếng phấn | `narron-video` |
| Bước 4 | Chừa vùng phụ đề ngay khi đặt bố cục ở bước 3, để khỏi phải dời hình về sau | `narron-video` |
| Bước 4 | Kiểm phụ đề đè chữ bằng máy. Phấn chồng phấn vẫn phải xem ảnh cả bài | `narron-video` |
| Bước 4 | Narron duyệt ngay lượt đầu: phụ đề tiếng Anh chỉ ở câu bảng không viết. Chỉ dùng phụ đề tiếng Anh cho mọi ID | `narron-video` |
| Bước 5 | Lesson cần thư mục, kiểu ảnh và stamp tiêu đề riêng. Đưa vào `references/lesson.md` của skill | `narron-thumbnail` |
| Bước 5 | Narron duyệt: ảnh bảng phấn có nhãn LESSON, tiêu đề kết bằng `Narron English Lesson`, không ghi A1. Giữ cho các ID sau | `narron-thumbnail` |
| Bước 6 | Mọi skill hỏi trạng thái bằng `pair_status.py` và `record` sau mỗi khâu | Cả bốn skill |
| Bước 6 | Script kiểm tra không được báo "đạt" khi nó chưa kiểm được. Thiếu dữ liệu để kiểm thì phải báo lỗi | `pair_status.py`, cả bốn skill |
| Bước 6 | Chạy một danh sách ID thì một ID lỗi không được làm dừng các ID khác | `pair_status.py`, cả bốn skill |
| Bước 7 | Việc có đáp án đúng sai (bên nào làm, file cũ có đổi không) để script làm, không để model tự suy luận | `pair_status.py` |
| Review bước 7 | Bốn trường hợp mới chỉ thử ở khâu viết. Phải thử cả lúc chuyển khâu: mp3 có mà `words.json` chưa, audio đã cũ mà video chưa có | `pair_status.py` |
| Review bước 7 | `SKILL.md` và `references/lesson.md` không được chỉ hai hướng khác nhau. Quy tắc chung cho cả hai bên phải nằm ở chỗ luôn được đọc | Cả bốn skill |
| Review bước 7 | So bảng bài học này với từng skill trước khi báo xong. Bước kiểm audio đã bị sót vì không skill nào nhận khâu audio | Cả bốn skill |
| Review bước 7 | File đã tạo không có nghĩa là Narron đã duyệt. Chỉ `record` sau khi duyệt, và lấy bản ghi đó làm dấu đã duyệt | `narron-video` |
| Review bước 8–9 | Làm hàng loạt thì phải dừng ở một bài mẫu cho mỗi khâu. Duyệt mẫu xong mới làm các bài còn lại | Cả bốn skill |
| Review bước 8–9 | `words.json` phải khớp chữ với kịch bản. Không khớp thì audio chưa xong, kể cả khi chưa `record` | `pair_status.py` |
| Review bước 8–9 | Câu so sánh dịch từ nguồn phải đọc lại như người học: hai vế có cùng loại không | `review-narron-episode` |
| Review bước 8–9 | Đáp án chỉ có một chữ ("Could.", "Will.") dễ bị đọc sai. Viết thành câu ngắn, ví dụ "The answer is could." | `narron-episode` |
| Review bước 8–9 | Nghe lại bằng model thứ hai, lớn hơn. Chỉ lượt cả hai cùng nghe sai mới đưa cho người nghe | `narron-video` |
| Mẫu A1-02 | Đáp án dài hơn ba chữ hoa thì dính chữ bên cạnh. Dùng `____` thay `___` | `narron-video` |
| Mẫu A1-02 | Sửa một chữ thành chữ dài hơn thì lau cả câu rồi viết lại, không dùng `over` | `narron-video` |
| Mẫu A1-02 | Lau bảng ngay trước câu có chữ mới, không lau ở đầu lượt, nếu câu đầu của lượt không có gì để viết | `narron-video` |
| Dựng 15 bài | Dấu phẩy ở cuối dòng trên bảng trông như chữ thừa. Bỏ dấu phẩy cuối dòng, giữ dấu chấm và dấu hỏi | `narron-video` |
| Dựng 15 bài | Mỗi ID dùng slot và hình có tiền tố riêng (`ns05_`...). NS-02 mượn slot của A1-06 nên bị lệch khung ngang | `narron-video` |
| Dựng 15 bài | Chữ vàng cỡ lớn có đuôi (f, g, y) dễ chạm dòng trên hoặc hình bên dưới. Phải phóng to từng khung, ảnh tổng không thấy rõ | `narron-video` |
| Dựng 15 bài | Khung ngang: tiêu đề đặt quá cao thì chạm khung gỗ. Kiểm riêng dòng đầu của mỗi cảnh | `narron-video` |
| Dựng 15 bài | Câu sai phải viết đủ cả câu rồi mới gạch. Viết thiếu "I" thì người học không biết sai ở đâu | `narron-video` |
| Dựng 15 bài | Duyệt ảnh tĩnh trước rồi mới xuất video đầy đủ, và xuất từng bài một, hai khung song song | `narron-video` |
| Dựng 15 bài | Từ dài 0 giây trong `words.json` có thể bị ghi giờ trễ. NS-05 "read aloud" trễ khoảng 1 giây mà phần kiểm chữ trễ không báo, vì nó so với chính mốc sai đó. Phải so khoảng trống giữa hai từ với sóng âm | `align_words.py`, `narron-video` |

## 2026-12-24: video mẫu A1-02

- Đã xuất `animation/A1-02-lesson/A1-02-lesson.vertical.mp4` và `A1-02-lesson.mp4`, dài 252,9 giây, khớp audio. Phụ đề `A1-02-lesson.en.srt`, 87 câu.
- Kiểm: không viết sớm, phụ đề không đè chữ, ảnh tĩnh hai khung không thấy chữ hay hình chồng nhau.
- Còn hai chữ viết trễ hơn mức 0,35 giây: "football." (câu 15) 0,40 và "Saturdays?" (câu 19) 0,47. Cả hai là chữ cuối câu, chưa sửa.
- Narron chưa nghe audio và chưa duyệt video. Chưa ghi `lesson audio` trong `stamps.json`.
- Narron chốt: lesson chỉ có phụ đề tiếng Anh. Đã xoá `.vi.srt` và `subs.vi.json` của A1-05, NS-02; sửa lệnh `srt`, skill `narron-video`, spec, plan, thiết kế và phiếu đăng A1-05.
- Chưa dựng các video lesson còn lại: chờ Narron duyệt mẫu này.

## 2026-12-24: video lesson A1-01

- Narron yêu cầu dựng tiếp A1-01. Đã xuất `animation/A1-01-lesson/A1-01-lesson.vertical.mp4`, `A1-01-lesson.mp4` và `A1-01-lesson.en.srt`.
- `board.json` mới. Phần dùng chung chỉ thêm: hình `ring`, các slot `tri1..3`, `land`, `town`.
- Kiểm: không viết sớm, phụ đề không đè chữ, xem ảnh hai khung mỗi 5 giây và các mốc gạch chéo.
- Còn ba chữ tính trễ quá 0,35 giây: "French." (câu 12) 0,41, "French?" (câu 14) 0,36, "France" (câu 20) 0,53. Chữ cuối là do mốc từ dài 0 giây.
- Khác cột Bảng vì bảng chỉ viết chữ được nói: không vẽ mũi tên đổi câu (câu 8, 14), không gạch chân (câu 13, 17); câu 16 viết "am" thay cho "Yes, I am."; câu 26 viết "not", "yes or no question" thay cho "+ not", "Are you ...?"; câu 9 giữ câu sai đã gạch cạnh câu đúng.
- Narron chưa nghe audio và chưa duyệt video. Chưa ghi `lesson audio`.

## 2026-12-24: video lesson A1-03

- Narron yêu cầu dựng tiếp A1-03. Đã xuất `animation/A1-03-lesson/A1-03-lesson.vertical.mp4`, `A1-03-lesson.mp4` và `A1-03-lesson.en.srt`.
- `board.json` mới, không sửa phần dùng chung.
- Kiểm: không viết sớm, phụ đề không đè chữ, xem ảnh hai khung mỗi 5 giây.
- Còn bốn chữ viết trễ quá 0,35 giây: "listening." và "listening?" ở câu 16 (0,45), "listening?" hai lần ở câu 19 (0,41 và 0,42).
- Khác cột Bảng vì bảng chỉ viết chữ được nói: không gạch dưới, không mũi tên đổi câu; câu 27 viết "verb ing", "yes or no" thay cho "verb-ing", "Are you ...?"; câu 29 viết "are you ____". Câu 9 và 19 giữ câu sai đã gạch cạnh câu đúng.
- Narron chưa nghe audio và chưa duyệt video. Chưa ghi `lesson audio`.

## 2026-12-24: video lesson A1-04

- Narron yêu cầu dựng tiếp A1-04. Đã xuất `animation/A1-04-lesson/A1-04-lesson.vertical.mp4`, `A1-04-lesson.mp4` và `A1-04-lesson.en.srt`.
- `board.json` mới, không sửa phần dùng chung.
- Kiểm: không viết sớm, phụ đề không đè chữ, xem ảnh hai khung mỗi 5 giây. Đã sửa chữ đè ở câu 5 và hình quá nhỏ ở câu 4, 20.
- Còn một chữ viết trễ quá 0,35 giây: "o'clock." câu 11 (0,36).
- Khác cột Bảng vì bảng chỉ viết chữ được nói: không có "1", "2+", mũi tên, gạch dưới, nhãn `bank` và `red`; câu 8 viết thêm "a thing is in a place"; câu 14 viết "is" rồi câu hỏi. Câu 9, 10 giữ câu sai đã gạch cạnh câu đúng.
- Narron chưa nghe audio và chưa duyệt video. Chưa ghi `lesson audio`.

## 2026-12-24: dựng 15 video lesson còn lại

Narron yêu cầu dựng hết không dừng chờ duyệt, dựng lại NS-02, và bỏ lệnh hoãn NS-05, NS-06. Agent Sonnet làm bảng, Opus xem ảnh, sửa, xuất video và kiểm.

**Đã xong:** NS-01 đến NS-06, A1-06 đến A1-12, A2-01, A2-02. Mỗi bài có video dọc, ngang và `.en.srt`, đã `record lesson video`. Cùng A1-01 đến A1-05 đã dựng trước, đủ 20 lesson có video.

**Đã kiểm ở cả 15 bài:** không viết sớm, phụ đề không đè chữ, video dài bằng audio, âm lượng trung bình khoảng -18,5 dB, đỉnh dưới -1 dB. Xem ảnh hai khung. Phần dùng chung `board.js`, `figures.js` chỉ thêm, không đổi slot hay hình cũ.

**Đã sửa khi duyệt:**

| Bài | Sửa |
| --- | --- |
| NS-02 | Khung ngang: chữ chạm khung trên. Cho slot riêng thay vì mượn của A1-06 |
| NS-01 | Chữ vàng chạm dòng trên: thu nhỏ, dời xuống |
| NS-03 | Khung ngang: hàng nhịp chạm chữ "you" |
| A1-11 | Câu sai thiếu "I": viết đủ "I love swim.", "I don't like wait.", "I hate be late." rồi gạch |
| A1-07 đến A1-12, A2-01, A2-02, NS-04 | Bỏ dấu phẩy cuối dòng hoặc giữa chữ trên bảng |
| NS-05 | Thu lại lượt 16, 17. Sửa mốc "read aloud" ở lượt 29 (sớm lên khoảng 1 giây). "also help", đồng hồ và "free talk" không còn chạm khung, chữ, trang giấy |

**Chữ viết trễ hơn mức 0,35 giây:**

| Bài | Chữ |
| --- | --- |
| A1-06 | please. 0,36 |
| A1-08 | yesterday? 0,39; yesterday. 0,41 |
| A1-09 | different. 0,37; yesterday. 0,43; They 0,40 |
| A1-10 | dinner? 0,37; pizza. 0,41 |
| A1-11 | swimming. 0,36; dancing 0,60 |
| A1-12 | better 0,38; best 0,38 |
| A2-01 | chỗ trống 0,38 |
| A2-02 | shopping. 0,44 |

A1-07 và sáu bài NS không có. Ngoài ra, ở vài bài có từ đầu câu bị ghi giờ trễ tới khoảng 0,4 giây trong `words.json` (đo bằng sóng âm), chưa sửa.

**Bảng trống từ 3 giây:** NS-01 6,5–10; NS-06 6–9; NS-03 khung dọc 8–11; A1-10 14,5–17,5; A1-11 8–11.

**Khác cột Bảng:** chủ yếu vì bảng chỉ viết chữ được nói.

**Cần Narron nghe hoặc quyết định:**

| Bài, lượt | Điểm |
| --- | --- |
| NS-05, 16 (khoảng 1:44) | "used controlled" máy vẫn nghe thành "use". Các từ khó comprehensibility, intelligibility, accentedness |
| A1-04, khoảng 1:51 | "there's" |
| NS-01, 22 | "turn" |
| A1-10, 12 | "It is go, and then a place." nghe hơi lạ |
| A1-12, 15 | "He" chưa được giới thiệu là ai |
| A2-02, 19–21 | Đáp án "I'm going to" không khớp chỗ trống "I, blank, see John" |
| NS-03 | "one second" bị gạch bỏ, trong khi lời nói là người ta chưa thống nhất |
| A1-06, A1-08 | Kim đồng hồ 9:45 gần trùng nhau; người và bánh ở khung ngang hơi nhỏ |

Chưa ai nghe audio hay xem video chạy, chỉ xem ảnh. Chưa ghi `lesson audio`.

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 16 mục: 4 đủ, 4 lướt, 8 thiếu.

Xem xong, người học chọn được in / on / at trong vài trường hợp cơ bản. Chưa hỏi đường, chỉ đường, chưa nói được câu mệnh lệnh, không có từ nào cho "cạnh, gần, dưới, sau". Mệnh lệnh và chỉ đường nằm ngay trong hàng kế hoạch của bài. **Đây là bài hụt nhiều nhất.**

Phần tự làm: 3/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

BC là trang British Council “in, on, at” (nguồn [4] của spec, mở lại ngày 2026-12-26).

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| dạng | Giới từ đứng trước danh từ: in the kitchen | spec “Bảng in, on, at” | lướt | Câu 4, 9, 15: chỉ nằm trong ví dụ |
| dạng | Hỏi và đáp nơi chốn: Where is…? It's… | bảng nguồn “6 Directions” | thiếu | Không có câu hỏi nào về nơi chốn |
| dạng | Mệnh lệnh khẳng định, có please | bảng nguồn “58 Imperatives”; spec “Mệnh lệnh” | lướt | Câu 18 “Come and sit at the table.” Không gọi tên, không giải thích |
| dạng | Mệnh lệnh phủ định: Don't… | bảng nguồn “58”; spec bảng Mệnh lệnh | thiếu | |
| cách tạo | Động từ nguyên mẫu đứng đầu, không có you | spec “Mệnh lệnh” | thiếu | Cả nhóm “cách tạo” trống |
| dùng khi | in: phòng, thành phố | BC; spec | đủ | Câu 4–8 “I am in the kitchen.” “They live in Helsinki.” (chưa có nước) |
| dùng khi | on: mặt phẳng, tên phố, xe buýt | BC; bảng nguồn “133a” | đủ | Câu 9–14 “The books are on the desk.” “Our shop is on the High Street.” “He's on the bus now.” |
| dùng khi | at: một điểm, chỗ làm một việc | BC; bảng nguồn “131” | đủ | Câu 15–18 “at school”, “at work”, “at the table” |
| dùng khi | next to, near, under, behind, in front of | bảng nguồn (near, next to); spec nguồn [5] | thiếu | Do spec: bỏ cả bảng vì chưa mở trang Cambridge; near không được đưa vào bảng |
| dùng khi | Chỉ đường: on the left / right, turn left / right, straight ahead, go to the end of the street | bảng nguồn “6 Directions” | thiếu | Spec có 3 câu nhưng lesson không dạy câu nào. turn left và on the right thiếu cả do spec (cấm vì Inventory không in) |
| dùng khi | Lúc nào dùng mệnh lệnh: chỉ đường, mời, nhờ, biển báo | spec “Mệnh lệnh”; bảng nguồn “58” | thiếu | |
| dấu hiệu | Cụm cần thuộc: at home, at school, at work, at the station | BC | lướt | Câu 15–17 có school, work. Không có at home, không có trạm hay ga |
| không dùng khi | Không nói on Helsinki, at the High Street | BC; bảng nguồn “133a” | đủ | Câu 7–8, 13 |
| không dùng khi | Ô tô, taxi: in, không phải on | BC “in a car / a taxi” | thiếu | Do spec: coi là một nhà in nên không dạy. Câu 14 chỉ nói về bus |
| lỗi hay gặp | on the left, không nói in the left / at the left | spec “Chỗ dạy sai nếu trộn dạng” | thiếu | |
| lỗi hay gặp | at school, at work không có the; in the kitchen có the | BC (các ví dụ) | lướt | Câu 4, 15, 17: có ví dụ, không nói gì |

Tổng: 4 đủ, 4 lướt, 8 thiếu. Để hàng khác: chuyển động into, along (A2-13); in / on / at chỉ thời gian (A2-14); there is / there are (A1-04); số nhà và cách đọc số (A1-06); let's (A2-18).

**Thử làm người học.** “I am in my room.” và “He is on the bus.” nói được. Câu phủ định và câu trả lời ngắn (“I'm not at work.” “Yes, I am.”) phải dựa vào A1-01, bài này không nhắc. “Are you ___ home?” phải đoán. “He is ___ the car.” dễ đoán sai thành “on” vì câu 14. “Nhà tôi cạnh ngân hàng” và “rẽ trái” không nói được.

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 3, 26 | “At is for a point, or a place where we do something.” | Quá rộng. Bếp cũng là chỗ ta làm việc gì đó, mà câu 4–5 lại dùng in | “At is for a point, like a table. And for places like school or work, when we think about what people do there.” |
| 14 | “For a bus, we say on, even when he is sitting inside.” | Không nói giới hạn, người học suy ra “on the car” | Thêm: “But in a car or a taxi, we say in.” |
| 14 | “There is one more on.” | Không tự nhiên | “We use on in one more way.” |
| 16 | “At tells us that place.” | Gượng, khó hiểu | “So we say at school.” |
| 18 | “The table is the point, and you are there.” | Trừu tượng với A1 | “You are by the table. So we say at the table.” |
| 27 | “Linnea is helping her mum find the way to her shop.” | “her shop” không rõ của ai | “Linnea is helping her mum find the way to the shop.” |
| 28 | “Which word is wrong?” | Câu sai trong podcast là “in the left”, mà lesson chưa hề dạy “on the left” | Dạy “on the left” trong phần chỉ đường, và đổi việc giao nghe (xem “Cần chốt”) |

### Ví dụ và phần tự làm

8 câu đúng (câu 4, 6, 9, 11, 14, 15, 17, 18) và 2 câu sai để tránh. Động từ chính: be, live, come/sit. Tình huống: 8 chỗ (bếp, thành phố, bàn học, phố, xe buýt, trường, chỗ làm, bàn ăn).
Ba câu lấy nguyên từ podcast (Helsinki, High Street, table); xe buýt cũng gắn với chuyện.
Cả 3 câu luyện (câu 20–25) lặp y nguyên câu vừa dạy, nên người xem chỉ cần nhớ, không phải chọn.

### Hình trên bảng

2 trong 14 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:31–0:34,6 | "I am inside it" nhưng trong hộp chỉ có một vòng tròn nhỏ | Vẽ người que trong phòng |
| 0:25–1:59 | Mỗi giới từ bị lau trước khi sang từ sau, không lúc nào thấy ba ví dụ cạnh nhau | Tổng kết giữ ba dòng: in the kitchen / on the desk / at school |
| 2:44–2:53 | Tổng kết chỉ có từ và hình, không có cụm mẫu | Thêm một cụm dưới mỗi từ |

### Nên thêm hoặc đổi

1. **Chỉ đường.** Là một phần của trục và là việc người học cần nhất ở thị trấn. Vẽ một bản đồ nhỏ. Cần mở spec cho turn left và on the right, có nguồn.
   “Where is the supermarket? Go to the end of the street and turn right. It's on the left.”
   “Turn left. Turn right. It's straight ahead. We say on the left, on the right.”
2. **Mệnh lệnh.** Hàng kế hoạch có ghi, bài chưa dạy. Không có nó thì không chỉ đường được.
   “To tell someone what to do, start with the verb. Don't say you. Sit down, please.”
   “To say no, put don't first. Don't talk to the driver.”
3. **Các từ chỉ vị trí khác.** Chỉ có in, on, at thì không tả được đồ vật và cửa hàng ở đâu. Spec cần bổ sung nguồn trước.
   “The bank is next to the shop. It's near the station.”
   “The bag is under the table. The car is in front of the house. The garden is behind it.”
4. **Hỏi nơi chốn và trả lời.** Người học phải hỏi được, không chỉ trả lời.
   “Where is the bank? It's on the High Street.” “Are you at home? Yes, I am. No, I'm not.”
5. **Ô tô và taxi.** Chặn lỗi do chính câu 14 gây ra.
   “On the bus, on the train. But in a car, in a taxi.”
6. **at home và cụm cần thuộc.** Dùng hằng ngày.
   “I'm at home. I'm at work. I'm at school. We don't use the with these three.”
7. **Sửa luật của at** ở câu 3 và 26 (xem phần "Câu nên sửa").
8. **Đổi bài luyện** sang câu mới, thêm một câu chỉ đường và một câu mệnh lệnh.
   “Number one. My keys are, blank, the table.” “You want your friend to sit. What do you say?”

### Cần chốt

- **Việc giao nghe phải đổi.** Podcast hỏi đúng chỗ "in the left" sửa thành "on the left", nên máy kiểm không cho lesson nói "on the left". Muốn dạy chỉ đường thì đổi việc giao nghe trong `pair.md` sang chi tiết khác của podcast. Podcast đã đăng, giữ nguyên.
- Spec đang cấm turn left và on the right vì Core Inventory không in. Cần tìm nguồn rồi mở ra; cả under, behind, in front of cũng vậy.
- Nếu bài quá 7 phút: giữ chỉ đường, mệnh lệnh, in a car, luật của at; rút ngắn phần next to / near / under.

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại toàn bộ `lesson.md` và `A1-05-lesson.txt` theo bản đồ mới trong `spec.md`. Podcast không đổi chữ nào. Audio, mốc chữ và bảng cũ thuộc lời cũ, chưa làm lại.

### Bản đồ → lượt

| Mục | Lượt | Người chỉ nghe các lượt này dùng được không |
| --- | --- | --- |
| D1 giới từ + danh từ | 4 | được |
| D2 Where / It's | 5 | được |
| D3 hỏi, trả lời ngắn | 6–7 | được |
| D4 mệnh lệnh, please | 8–9 | được |
| D5 Don't | 10 | được |
| C1 động từ đứng đầu, không you | 11–12 | được |
| U1 in | 13–14 | được |
| U2 on | 15–16 | được |
| U3 on xe buýt, tàu, máy bay | 17–18 | được |
| U4 at | 19–20 | được |
| U5 next to, near | 21–22 | được |
| U6 under, in front of, behind | 23–24 | được khi có hình trên bảng |
| U7 straight ahead, end of the street | 25–26 | được |
| U8 turn, on the left / right | 27–29 | được khi có hình |
| U9 biển báo, nhờ | 30–31 | được |
| S1 at home / school / work | 32–33 | được |
| N1 in a car, a taxi | 34 | được |
| L1 on the left | 35 | được |
| L2 in Helsinki, on the High Street | 36–37 | được |

Phần tự làm: lượt 38–46. Sang podcast: lượt 47–51.

### Nên thêm hoặc đổi

| Mục trong review | Đã làm |
| --- | --- |
| 1. Chỉ đường | Lượt 25–29, bản đồ nhỏ |
| 2. Mệnh lệnh | Lượt 8–12 |
| 3. Từ chỉ vị trí khác | Lượt 21–24 (under, behind, in front of dùng chung hai lượt) |
| 4. Hỏi và trả lời nơi chốn | Lượt 5–7 |
| 5. Ô tô, taxi | Lượt 34, câu 2 phần tự làm |
| 6. at home, không the | Lượt 32–33, nói «usually» |
| 7. Sửa luật của at | Lượt 19–20 |
| 8. Bài luyện câu mới | Bốn câu, cả bốn câu trả lời đều mới, một câu mệnh lệnh, một câu chỉ đường |

Câu nên sửa: không dùng lại câu nào trong bảng đó. Việc giao nghe đổi sang «khách sạn ở đâu khi mẹ Linnea xuống xe» (đáp án trong `pair.md`). Tiêu đề lesson viết lại theo cả bản đồ.

### Ghi lại

- Số từ: khoảng 870; 51 lượt.
- Nguồn mở lần này: British Council «in, on, at» và «Adverbials of location» (đọc lại), «Finding the library» (A1), «Giving directions – transcript» (Teens), và một lần tìm trên web.
- Chỗ còn mở: `auto/gaps.md`. Quyết định: `auto/decisions.md`.
- Để đạt giới hạn một phần tư lượt dùng từ của podcast, câu 4 phần tự làm và câu tổng kết dùng road thay street.
- Chưa kiểm: nghe giọng đọc, bảng và hình.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 33 | With these, we usually don't use the word the. I'm at home. My sister is at school. | Bỏ câu dài về quy tắc, thay bằng hai ví dụ |

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` viết mới cho lời 51 lượt: 226 op, 46 bảng trước thẻ podcast. `check`, `checks.py visuals` và `pack` đều đạt.
- Khác cột Bảng: thêm vào bảng khi còn cùng ý; đầu mục đổi theo lời nói thật (`2. How do we make these sentences?`, `4. learn as one piece`), thêm `6. common mistakes`.
- Lượt 17–18: chỉ vẽ xe buýt (bỏ tàu, máy bay vì ba hình chen nhau), rồi ba dòng `on the bus / a train / a plane`.
- Lượt 34: vẽ ô tô và taxi, không vẽ xe buýt ghi `on`. Lượt 47: hai cột thay ba khối có hình.
- Hình còn thiếu: chìa khoá đặt trên mặt bàn (lượt 39 vẽ chìa và bàn riêng). `car_front` nằm bên trái nhà, chưa rõ nghĩa «phía trước».
- Gói đăng viết lại theo tiêu đề mới; `wide.jpg`, `short.jpg` giữ nguyên. Chưa kiểm: bảng với giọng đọc thật.
- Xem lại ảnh bảng (2026-12-26): cửa hàng đứng trên con phố (dòng 16); chỉ tô vàng chữ `the` cuối (dòng 33); có hình chìa khoá trên mặt bàn (dòng 39); hình nhà, ô tô, vườn vẽ lại nên rõ trước và sau.
