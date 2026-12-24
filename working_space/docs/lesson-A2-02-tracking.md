# Tracking: A2-02 (podcast và lesson)

## Bước 1. Đặc tả (2026-12-23)

- `lesson-academic-spec`: viết [A2-02.md](../lesson_plan/beginning_to_c2/A2-02.md), đánh dấu Rồi.
- `correct-lesson-spec` với `bmad-deep-recon` chạy trong một agent (không chia sub-agent): [research.md](../../_bmad-output/planning-artifacts/research/domain-a2-02-printed-wording-of-teachable-forms-2026-12-23/research.md), đánh dấu Reviewed.
- Khi viết tập: sửa khoá câu trong đặc tả. Khoá cũ chỉ cho câu in sẵn nên chuyện podcast không viết được. Khoá mới: câu dạy và lesson dùng câu in; chuyện podcast được đặt câu mới theo hai khung đã khoá.

## Bước 2. Kịch bản (2026-12-23) — chờ Narron duyệt

Đã đọc: đặc tả, SPEC podcast, SPEC lesson, `scenario_rule.md`, `references/lesson.md`, A1-01.txt, A1-07.txt, A2-01 scenario, A1-05 pair/lesson/tracking.

Đã viết: pair.md, podcast (scenario, guest_into, txt), lesson (lesson.md, txt). Thêm giọng Bruno: `am_onyx`.

| Kiểm tra | Kết quả |
| --- | --- |
| Podcast | khoảng 1.950 từ, 12,2 phút ở 160 từ/phút; 4 `[clear]` |
| Lesson | 28 lượt, 427 từ, 3 khoảng lặng |
| `pair_status.py A2-02` | liên kết đạt |

### Đối chiếu lesson với đặc tả

**Thiếu hoặc sai, đã sửa**

| Đặc tả nói | Kịch bản | Đã sửa |
| --- | --- | --- |
| going to + nguyên mẫu; ví dụ nơi chốn là `I'm going to go to the supermarket` | Bản đầu ghép `I'm going to go to the shops` (không in trong đặc tả) | Đổi sang câu supermarket |
| will trong thông báo không phải quyết định mới | Bản đầu chỉ nói "That is news" | Thêm "nobody is deciding in your head", tổng kết thêm station news |
| Độ dài 400–550 từ | 396 từ | Thêm câu, còn 427 |

**Cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Ba từ delay, flight | Lesson không có phần từ vựng |
| won't, câu hỏi what, câu hỏi với will | Tối đa ba điểm; câu hỏi what với will không có nguồn |
| Câu trả lời ngắn, dự đoán | Đặc tả không dạy |
| I'm seeing him (A2-01) | Tập khác |
| Các thông báo khác | Chỉ cần một câu cho điểm ba |

Câu ghép, không in nguyên văn: câu mở `I will buy some` / `I am going to buy some`, và các khung `I, blank, …` trong phần thử.

## Chưa kiểm

- Chưa có người nghe hay đọc duyệt. Chưa thu, chưa dựng.
- Chưa chạy `review-narron-episode`.
- Độ dài tính bằng số từ, chưa đo audio.
- Hình: chưa có tàu hoả và vali trong `figures.js`; kịch bản bảng dùng xe buýt.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Đặc tả | Khoá "chỉ những câu dưới đây" không chừa chỗ cho câu của chuyện | `lesson-academic-spec`, `narron-episode` |
| Đặc tả | Cambridge Dictionary, Cambridge Grammar và Oxford trả 403; không có đường thay cho nhãn bậc từ | `lesson-academic-spec` |

## Review (2026-12-23, `review-narron-episode`, cả hai bên)

Đã kiểm: `pair_status.py`, đối chiếu kịch bản với đặc tả, hai SPEC, `scenario_rule.md`, đếm từ, đọc từng câu có will và going to.

| Bên | Trước khi sửa | Sau khi sửa (tự kiểm, chưa có người duyệt) |
| --- | --- | --- |
| Podcast | chưa đạt | đạt. 1.940 từ, 12,1 phút; 4 `[clear]` |
| Lesson | chưa đạt | đạt. 28 lượt, 3 khoảng lặng |
| Liên kết | đạt theo script, lệch chỗ bà cụ đứng | đạt |

Lỗi chính đã sửa:

- Podcast: lần dừng 1 và 3 liệt kê lại câu khách; câu `[clear]` lần dừng 3 cấm `I'm going to help you` mà không nguồn nào nói vậy; `I'm going to send you a photo` và `It's going inside` cho việc vừa quyết; `This time I arrive`; `We'll see` (cách dùng will không có trong đặc tả); đoạn bà cụ hỏi lại chuyện đã biết; vài câu kiểu văn viết hoặc đọc kiểm đồ.
- Lesson: phủ định và câu hỏi chỉ nói `not` / `are`; câu thử 3 dùng `I am going to lose my match` (dự đoán, thuộc B1-02); `depart` chưa giải nghĩa; lesson đặt bà cụ trên sân ga còn podcast đặt ở ghế bên.

Còn mở cho người duyệt:

- `There will be a delay of two hours`: câu ví dụ trong danh sách A2 Key; không nguồn nào nói đây là cách dùng will nào.
- `The train will now depart from Platform 9`: trang nguồn không gọi tên cách dùng; lesson giải thích là tin báo. Một nhà in (British Council).
- Lời hứa (`I'll be careful with the shirt`): chỉ dựa một câu `We'll send you an email`.
- Chuyện dùng hiện tại tiếp diễn (`Are you really coming?`, `I'm coming`, `is waiting`) và hiện tại đơn cho giờ (`My flight leaves at eleven`): tự nhiên, không dạy.
- Nhãn bậc Cambridge của delay, platform, flight vẫn chưa đọc được.
- Người nghe thử một lần: hai thông báo và đoạn trễ chuyến bay.

## Bài học cho workflow

| Lỗi review bắt được | Đưa vào |
| --- | --- |
| Lần dừng liệt kê lại các câu khách vừa nói | `narron-episode` |
| Câu `[clear]` cấm một dạng mà không nguồn nào cấm | `narron-episode` |
| Lời thoại quanh bài dùng going to cho việc vừa quyết, ngược với bài | `narron-episode`: soát từng will và going to |
| Câu thử trong lesson lấy câu dự đoán từ mục đối chiếu | `lesson-academic-spec`: tách câu dự đoán khỏi danh sách được trích |

## Sửa sau review (2026-12-24)

Đổi lời lượt 4 và 24, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
