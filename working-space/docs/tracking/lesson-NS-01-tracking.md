# Tracking: lesson NS-01

## Bước 1. Kịch bản (2026-12-23) — đã viết, chờ Narron duyệt

### Tài liệu đã đọc

[NS-01.md](../lesson_plan/english-listening-speaking-practice/NS-01.md), [spec lesson](../../_bmad-output/specs/spec-lesson-video/SPEC.md), [NS-01.txt](../dialogue/episodes/NS-01.txt), `guest_into.md`, `upload.md` của podcast, mẫu NS-02, `figures.js`, `pair_status.py`.

### Việc đã làm

1. `pair_status.py plan`: podcast bỏ qua, lesson viết. `snapshot` trước khi viết.
2. Viết [pair.md](../lesson/english-listening-speaking-practice/NS-01/pair.md), [lesson.md](../lesson/english-listening-speaking-practice/NS-01/lesson.md), sinh [NS-01-lesson.txt](../dialogue/episodes/NS-01-lesson.txt) từ cột lời.
3. Đối chiếu từng mục, sửa, sinh lại file lời.

### Thiếu hoặc sai (đã sửa)

| File bài nói | Kịch bản thiếu hoặc sai | Đã sửa |
| --- | --- | --- |
| Câu mỏng nói về nghĩa (意味のわからないもの) | Viết "something you do not understand", bỏ chữ meaning | "something whose meaning you do not understand" |
| Câu định nghĩa nhại | Chỉ có lời tóm "imitate… same speed" | Dùng lại nguyên cụm "just imitate and pronounce the English you hear exactly as it is" |

### Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| Trễ 0,5 giây, đuổi theo audio | Thuộc NS-03 |
| Nói cùng lúc | NS-02 |
| Số lần, số phút, tốc độ 0,75 và 1,25, lịch 30 ngày | Không thuộc tập này |
| Nhìn hay không nhìn script lúc nhại | Trang in cả hai, còn mở |
| Điểm TOEFL 8 → 23, 27 | Lời một người, không thành đích |
| Bốn lý do nghe không ra, công cụ, ghi âm giọng mình | Ngoài phạm vi |
| Can-do A2 | Không phải kết quả của thao tác |

### Ngoài file bài và còn mở

- Lượt 22–25: người xem nghe câu mẫu rồi nói lại trong khoảng lặng. File bài chỉ nói nhại cùng tốc độ sau khi đã hiểu, không nói nhại lúc nào. Cách đuổi theo của bài gốc thuộc hàng khác, nên khoảng lặng là lựa chọn làm bài tập, cần Narron duyệt.
- Câu mẫu "Can we meet at the station after work?" và ví dụ `fast`, `coffee` là của lesson, không khóa từ mới.
- "A thin effect means you do not get much from it" là lời giải nghĩa dễ của "thin effect".

### Số liệu và chưa kiểm

- 30 lượt, hai dòng `[pause 4]`, 400–550 từ, liên kết đạt.
- Chưa kiểm: thời lượng, khoảng lặng đủ không, người học A2 thử, bảng (chưa có `board.json`).
- Hình chưa có: điện thoại đang phát audio.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-01 | Khung NS hỏi người xem làm theo "đúng cách của file bài", nhưng NS-01 chỉ khóa thứ tự, không khóa thời điểm nói | spec CAP-4 |

## Review (2026-12-23)

Đã kiểm: `pair_status.py`, đối chiếu từng mục với file bài và podcast. Kết quả: đạt sau khi sửa 3 lượt; liên kết đạt.

| Lượt | Lỗi | Đã sửa |
| --- | --- | --- |
| 4 | "There are three steps" đặt sau "one writer's post": bài gốc chia năm mục, tập chỉ lấy một phần | "Today we use three steps from that post…" |
| 17 | Không lượt nào nói shadowing là gì | Dùng câu định nghĩa file bài: "Shadowing is a simple practice method where…" |
| 27 | Tổng kết đọc thành bốn bước | "Check the script until you understand the content." |

Còn mở: khoảng lặng nhại sau (lượt 22–25) là lựa chọn làm bài tập, file bài không khóa; câu định nghĩa và câu "thin effect" là lời một người viết; người học A2 thử lượt 15.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-01 | Bài NS phải nói một câu "phương pháp này là gì" trước hoặc khi làm mẫu; và không nói "có N bước" như thể nguồn chỉ có N | spec CAP-4 |

## Sửa sau review (2026-12-24)

Đổi lời lượt 22, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
