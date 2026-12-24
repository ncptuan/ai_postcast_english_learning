# Tracking: lesson NS-04

## Bước 1. Kịch bản (2026-12-23) — đã viết, chờ Narron duyệt

### Tài liệu đã đọc

[NS-04.md](../lesson_plan/english-listening-speaking-practice/NS-04.md) (dòng 1–150 và mục "Chỗ dạy sai nếu trộn"; phần còn lại của file không đọc), [spec lesson](../../_bmad-output/specs/spec-lesson-video/SPEC.md), [NS-04.txt](../dialogue/episodes/NS-04.txt), tiêu đề trong `upload.md`, mẫu NS-02, `figures.js`, `pair_status.py`.

### Việc đã làm

1. `pair_status.py plan`: podcast bỏ qua, lesson viết. `snapshot` trước khi viết.
2. Viết [pair.md](../lesson/english-listening-speaking-practice/NS-04/pair.md), [lesson.md](../lesson/english-listening-speaking-practice/NS-04/lesson.md), sinh [NS-04-lesson.txt](../dialogue/episodes/NS-04-lesson.txt) từ cột lời.
3. Đối chiếu từng mục, sửa, sinh lại file lời.

### Thiếu hoặc sai (đã sửa)

| File bài nói | Kịch bản thiếu hoặc sai | Đã sửa |
| --- | --- | --- |
| better to use the same text for 3 consecutive days than once a day | Thêm "with a new text" | Bỏ cụm đó |
| 10 lần và 5 lần là cùng một bài | Nói các số đến từ nhiều chỗ | "These numbers do not make one rule" |
| naturally overlay | Thiếu "naturally" | Thêm |
| Short materials: câu khuyên | Viết "likes short audio" | "says to use short audio" |

### Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| 5–10 phút một đoạn một ngày, 10 ngày, 2 tháng, pronunciation perfect | Liều và điều kiện dừng của một người, dễ thành đích |
| 5–10 giây, nói chậm | Bài báo gốc trả 410 |
| Số của trang hướng dẫn, liều của lubrizy | Số khác, hàng khác |
| 0,5 giây, ghi chép, script | NS-03, NS-01 |
| Can-do A2 | Không phải kết quả của thao tác |

### Ngoài file bài

- Hai câu chung là câu của chuyện, không phải câu của file bài. Câu "If you get stuck, say the sentence again" là lời Narron trong podcast, không phải claim có nguồn.
- Người xem nói cùng lúc với Narron, theo việc "chồng giọng lên audio" của người viết. Hai lượt, không phải mười: lượt 25 nói rõ.

### Số liệu và chưa kiểm

- Hai dòng `[pause 2]`, 400–550 từ, liên kết đạt.
- Chưa kiểm: thời lượng, thời gian chuẩn bị, người học A2 thử, bảng.
- Hình chưa có: điện thoại, hàng phách, vạch audio có đoạn cắt, ba ô ngày, cái mũ.
- Podcast NS-04 chưa có video (`pair_status.py`).

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-04 | Khi so "A tốt hơn B", không thêm điều kiện cho vế B | `narron-episode` |

## Review (2026-12-23)

Đã kiểm: `pair_status.py`, đọc trọn file bài (cả phần lần viết chưa đọc), đối chiếu từng mục với file bài và podcast. Kết quả: đạt sau khi sửa; liên kết đạt.

| Lượt | Lỗi | Đã sửa |
| --- | --- | --- |
| 1 | Câu mở nói như chuyện của mọi người, mạnh hơn lời một người | "Maybe you play a long video…" |
| 6 | "worked on just one piece": người đó làm 8–10 đoạn, mỗi lúc một đoạn | "one piece at a time" |
| 7–8 | Nói người viết đã dừng video sau từng câu. File bài: đó là câu hỏi của người viết | "could practice only a few sentences. The other choice was to stop…" |
| 9 | Chỉ "plays", bỏ việc luyện (聴いて練習) | "listens… and practices it" |
| 13 | Mẹo khuyên bị kể thành việc người viết làm | "The writer also says to repeat…" |
| 19 | Khẳng định có chỗ ngừng trong bản thu chưa có | "Hear the two parts." |
| 23, 25 | "say the sentence again" đặt ngay trước lượt nói cùng, không làm theo được | Chuyển câu chung sang lượt 25 |

Còn mở: khoảng chuẩn bị 2 giây; "If you get stuck, say the sentence again" là câu của chuyện, không có nguồn; người học A2 thử.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-04 | Câu hỏi hoặc lời khuyên của nguồn không được kể thành việc người đó đã làm | `narron-episode` |
| NS-04 | Đọc trọn file bài NS trước khi viết | `narron-episode` |

## Sửa sau review (2026-12-24)

Đổi lời lượt 14, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
