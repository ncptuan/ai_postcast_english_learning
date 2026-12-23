# Tracking: lesson A2-01

## Bước 1. Kịch bản (2026-12-23) — chờ Narron duyệt

Đã đọc: [A2-01.md](../lesson_plan/beginning_to_c2/A2-01.md), SPEC lesson, `references/lesson.md`, `A2-01.txt`, scenario, guest_into, A1-05 pair/lesson/tracking. Podcast chỉ đọc.

Đã viết: [pair.md](../lesson/beginning_to_c2/A2-01/pair.md), [lesson.md](../lesson/beginning_to_c2/A2-01/lesson.md), [A2-01-lesson.txt](../dialogue/episodes/A2-01-lesson.txt).

35 lượt, 436 từ, 3 khoảng lặng.

### Đối chiếu lesson với đặc tả

**Thiếu hoặc sai, đã sửa**

| Đặc tả nói | Kịch bản thiếu | Đã sửa |
| --- | --- | --- |
| Phủ định chưa khoá, không dạy | Bản đầu có "I'm not meeting Jane at this moment" | Đổi thành "Where is Jane now?" |
| Độ dài 400–550 từ (SPEC lesson) | Bản đầu 393 từ | Thêm hai lượt nối, không thêm quy tắc |

**Cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Phủ định, câu trả lời ngắn, động từ không dùng ở tiếp diễn | Đặc tả chưa khoá |
| going to, will, hiện tại đơn cho lịch trình | Thuộc tập khác; không đối chiếu |
| flight, ticket, platform như từ mới | Chưa khoá; lesson không dạy từ vựng |
| Are you doing anything interesting this weekend? | Đã đủ hai kiểu câu hỏi |

## Chưa kiểm

- **Đặc tả A2-01 còn ghi "CHƯA XONG: thiếu nguồn"** (hàng chưa đánh dấu Rồi).
- Ba câu chung là câu của chuyện podcast theo khuôn đã khoá, không phải câu in trong nguồn.
- Lỗi "I meeting" và "what you are doing" suy từ dạng và câu hỏi đã in; đặc tả không in câu sai.
- `scenario.md` nói guest key của Minjun còn rỗng; không kiểm lại. Audio podcast đã có.
- Chưa có người duyệt. Chưa thu, chưa dựng. Chưa chạy `review-narron-episode`.
- Hình cần thêm: tờ lịch, đồng hồ, hai người, tấm vé, máy bay.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Đặc tả | Đặc tả chưa xong vẫn được dùng để viết tập | `narron-episode` |

## Review (2026-12-23, review-narron-episode, chỉ lesson)

Đã kiểm: `pair_status.py`, đối chiếu từng mục file bài, câu sai/câu cấm, bảng khi tắt tiếng, hình, bảng chỉ viết chữ được nói, ba câu hỏi, việc giao nghe, gloss của podcast (chỉ đọc). Podcast không chấm (đã thu).

Kết quả trước khi sửa: lesson chưa đạt. Đã sửa (cả `lesson.md` và txt):

| Lượt | Lỗi | Sửa |
| --- | --- | --- |
| 8 (bảng) | Viết Jane, Saturday, 8 mà Narron không nói | Viết name, day, hour |
| 10, 16 | "We takes are", "He takes is" nghe như câu sai ngữ pháp | With we, use are. / With my father, use is. |
| 18 | Câu chuyển ý rối | Now you can say a plan. Next, ask about a plan. |
| 33 | "Minjun is writing" là nghĩa đang xảy ra, lẫn vào bài về kế hoạch | Minjun needs to send him a card with the plan. |
| 34 | Narron tự gọi mình ngôi thứ ba | After I leave, ... |

Các câu file bài không dạy, cố ý (chưa ghi ở bước 1): Nareene's playing basketball, I'm seeing him at 11.00, We are meeting John, They are seeing Helen: cùng khuôn, thêm tên mới.

Sau khi sửa: lesson đạt, `liên kết đạt`. Vẫn mở: đặc tả A2-01 còn "CHƯA XONG: thiếu nguồn"; chờ Narron duyệt; chưa thu.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Review | Nói về từ (We takes are) dễ nghe thành câu sai; dùng "With we, use are" | `narron-episode` references/lesson.md |
