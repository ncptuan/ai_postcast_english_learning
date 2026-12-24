# Tracking: lesson NS-03

## Bước 1. Kịch bản (2026-12-23) — đã viết, chờ Narron duyệt

### Tài liệu đã đọc

[NS-03.md](../lesson_plan/english-listening-speaking-practice/NS-03.md), [spec lesson](../../_bmad-output/specs/spec-lesson-video/SPEC.md), [NS-03.txt](../dialogue/episodes/NS-03.txt), tiêu đề trong `upload.md` của podcast, mẫu NS-02, `figures.js`, `pair_status.py`.

### Việc đã làm

1. `pair_status.py plan`: podcast bỏ qua, lesson viết. `snapshot` trước khi viết.
2. Viết [pair.md](../lesson/english-listening-speaking-practice/NS-03/pair.md), [lesson.md](../lesson/english-listening-speaking-practice/NS-03/lesson.md), sinh [NS-03-lesson.txt](../dialogue/episodes/NS-03-lesson.txt) từ cột lời.
3. Đối chiếu từng mục, sửa, sinh lại file lời.

### Thiếu hoặc sai (đã sửa)

| File bài nói | Kịch bản thiếu hoặc sai | Đã sửa |
| --- | --- | --- |
| Độ dài 400–550 từ (spec) | 382 từ | Thêm hai lượt, không thêm claim mới |

### Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| Nói cùng lúc, liều 5–10 phút | NS-02 |
| Ghi chép, script, hiểu nghĩa | NS-01 |
| Số giây của trang ShadowingEnglish, một phần tư giây, chorusing.com | Không thành quy tắc, không cần để dạy trục |
| Nhìn hay không nhìn script | Còn mở |
| Can-do A2, nghĩa từ điển của delay và repeat | Không phải kết quả của thao tác |

### Ngoài file bài

- Ba câu chung là lời podcast diễn lại câu của ericb100. File bài nói "mimic what was said", podcast nói "the way the line was said".
- "A delay is how far you are behind the speaker" là lời giải nghĩa dễ, không phải nghĩa từ điển.
- "Did you hear my voice go up at the end?" phụ thuộc bản thu. Phải nghe lại audio.

### Số liệu và chưa kiểm

- Hai dòng `[pause 4]`, 400–550 từ, liên kết đạt.
- Chưa kiểm: thời lượng, người học A2 thử, bảng (chưa có `board.json`).
- Hình chưa có: điện thoại, hàng phách, đường giọng, cái bát.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-03 | Số chỉ là lời một người phải đi kèm tên người nói trong cùng câu, không đứng một mình trên bảng | `narron-episode` |

## Review (2026-12-23)

Đã kiểm: `pair_status.py`, đối chiếu từng mục với file bài và podcast. Kết quả: đạt sau khi sửa; liên kết đạt.

| Lượt | Lỗi | Đã sửa |
| --- | --- | --- |
| 16 | "a one second delay makes no sense" bỏ chữ shadow, nghe như bác mọi độ trễ | "shadowing with a one second delay makes no sense" |
| 21 | Khẳng định giọng đi lên cuối câu trước khi có bản thu | "Did you hear how my voice moved?" |
| 22 | Bảng viết "after me", Narron không nói | `Your turn` |

Còn mở: nhịp khoảng lặng 4 giây; vẽ đường giọng phải theo bản thu; người học A2 thử.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-03 | Lời lesson không tả âm thanh (lên, xuống giọng) của bản thu chưa có | `narron-episode` |

## Sửa sau review (2026-12-24)

Đổi lời lượt 8, 14–25, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
