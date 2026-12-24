# Tracking: lesson A1-12

## Bước 1. Kịch bản (2026-12-23) — chờ Narron duyệt

Đã đọc: [A1-12.md](../lesson_plan/beginning_to_c2/A1-12.md), SPEC lesson, `references/lesson.md`, `A1-12.txt`, scenario, guest_into, A1-05 pair/lesson/tracking. Podcast chỉ đọc.

Đã viết: [pair.md](../lesson/beginning_to_c2/A1-12/pair.md), [lesson.md](../lesson/beginning_to_c2/A1-12/lesson.md), [A1-12-lesson.txt](../dialogue/episodes/A1-12-lesson.txt).

31 lượt, 407 từ, 3 khoảng lặng.

### Đối chiếu lesson với đặc tả

**Thiếu hoặc sai, đã sửa**

| Đặc tả nói | Kịch bản thiếu | Đã sửa |
| --- | --- | --- |
| Quy tắc -er / -est chỉ cho từ một âm tiết | Bản đầu nói "put the before it, and add e s t" như quy tắc chung | Thêm "With these short words" |

**Cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Very trước dạng so sánh | Đặc tả không phát biểu thành quy tắc; lesson chỉ nói very không so sánh |
| more / most, as … as, less, least, much/far + so sánh | Ngoài tập |
| me hay I sau than | Đặc tả không dạy |
| She's taller than Michelle, I am better at writing, Tom is the oldest in the class, She's a very tall girl | Dùng câu ghép cùng mẫu; không thêm tên, old, writing |
| not very + tính từ | Câu mẫu dùng high, không phải từ của tập |
| Scottish mountains, little, big | Ngoài ba từ |

## Chưa kiểm

- tallest, smaller, smallest là dạng suy từ quy tắc (đặc tả ghi độ tin vừa).
- "Very tall" không so sánh: đặc tả ghi phần này dựa trên cách dùng, không phải lệnh cấm.
- Tiêu đề podcast ghi Nigerian accent theo Accent; dòng Giọng thu trong guest_into còn ghi "Chưa chọn", cần Narron nghe audio.
- Chưa có người duyệt. Chưa thu, chưa dựng. Chưa chạy `review-narron-episode`.
- Hình cần thêm: hai người cao thấp, nhóm người, người đứng một mình, hai căn phòng, máy ảnh.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Lesson | Quy tắc hình thái phải kèm phạm vi từ (một âm tiết) | `narron-episode` references/lesson.md |

## Review (2026-12-23, review-narron-episode, chỉ lesson)

Đã kiểm: `pair_status.py`, đối chiếu từng mục file bài, câu sai/câu cấm, bảng khi tắt tiếng, hình, bảng chỉ viết chữ được nói, ba câu hỏi, việc giao nghe, gloss của podcast (chỉ đọc). Podcast không chấm (đã thu).

Kết quả trước khi sửa: lesson chưa đạt. Đã sửa (cả `lesson.md` và txt):

| Lượt | Lỗi | Sửa |
| --- | --- | --- |
| 3 | "puts one next to one" khó hiểu | Taller than compares two. |
| 12 | "these short words ... before it" lệch số | With a short word like tall or small, add e s t, and put the before it. |
| 15 | better không có ví dụ | Thêm câu file bài: I am better at writing. |
| 27 | "for strong, with no comparing" sai tiếng Anh | Very makes a word strong, and it does not compare. |
| 30 | "Where does Ada say is the best place" khó cho A1 | Listen to Ada. Where is the best place for Tom? |

Sau khi sửa: lesson đạt, `liên kết đạt`. Còn chờ Narron duyệt; chưa thu. Vẫn mở: tallest, smallest là dạng suy từ quy tắc; nghe để xác nhận giọng Nigerian của podcast.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Review | Mỗi dạng được nêu (better) cần một câu ví dụ | `narron-episode` references/lesson.md |

## Sửa sau review (2026-12-24)

Đổi lời lượt 15, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
