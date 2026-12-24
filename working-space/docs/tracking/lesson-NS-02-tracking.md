# Tracking: lesson NS-02

## Bước 1. Kịch bản (2026-12-23) — đã viết, chờ Narron duyệt

### Tài liệu đã đọc

[NS-02.md](../lesson_plan/english-listening-speaking-practice/NS-02.md), [spec lesson](../../_bmad-output/specs/spec-lesson-video/SPEC.md), [scenario.md](../lesson_plan/english-listening-speaking-practice/conversations/NS-02/scenario.md), [NS-02.txt](../dialogue/episodes/NS-02.txt), `guest_into.md`, `upload.md` của podcast, mẫu A1-05, `figures.js`, `pair_status.py`.

### Việc đã làm

1. `pair_status.py plan`: podcast bỏ qua, lesson viết. `snapshot` trước khi viết.
2. Viết [pair.md](../lesson/english-listening-speaking-practice/NS-02/pair.md).
3. Viết [lesson.md](../lesson/english-listening-speaking-practice/NS-02/lesson.md) và sinh [NS-02-lesson.txt](../dialogue/episodes/NS-02-lesson.txt) từ cột lời.
4. Đối chiếu từng mục, sửa, sinh lại file lời.

### Thiếu hoặc sai (đã sửa)

| File bài nói | Kịch bản thiếu hoặc sai | Đã sửa |
| --- | --- | --- |
| Trục: mimic the tone and accent | Bước ba chỉ nói "listen to" tone và accent | "Try to mimic the tone and the accent" |
| Liều là của lubrizy, một người | Thêm "one or two sentences are enough", file không có | Bỏ |
| short pieces thay vì a long conversation từ đầu | Thêm lý do "too much to follow", file không có | Lấy đúng câu của lubrizy |
| "off the beat" là a jumbled mess | Thêm cách sửa "stop, go back" không có trong file | Thay bằng lời "jumbled mess" |
| too stressful là lời một người | Viết "some people" và khuyên "take a break" | "One learner tried shadowing and found it too stressful" |

### Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| Định nghĩa trễ một giây, trang ShadowingEnglish | Hàng NS-03. Lesson chỉ nói "There are other ways too" |
| Nhắc lại sau khi người nói dừng | Hàng NS-03. Vì vậy khoảng lặng là lúc chuẩn bị, không phải lúc nhắc lại |
| Tên chorusing, corusing | Không khóa làm tên |
| Bốn lời chia ý, trừ too stressful | Lesson ngắn; không gộp thành một kết quả |
| Hai bình luận Reddit | Không gọi tên cách nói cùng lúc |
| Can-do A2, mục Cambridge Dictionary | Không phải kết quả của thao tác |
| rhythm, pronunciation, natural speed là lý do của lubrizy | Câu chung có rhythm và pronunciation; lesson không nói chúng được cải thiện |

### Ngoài file bài

- Ba câu chung là câu khép của podcast, không phải câu nguyên văn của file bài. "Intonation" và "practice carefully" đến từ podcast.
- "Does it sound warm?" là ví dụ cho tone, chữ warm lấy từ podcast.

### Số liệu và chưa kiểm

- 30 lượt, hai dòng `[pause 2]`. Số từ: xem `pair_status.py` (400–550). Liên kết đạt.
- Chưa kiểm: thời lượng, hai lượt nói theo có đủ thời gian chuẩn bị không, người học A2 thử, hình và bảng (chưa có `board.json`). Khung NS chưa được làm thử lần nào trước bài này.
- Hình chưa có: điện thoại, hàng phách, đường giọng, cái cửa.

## Review (2026-12-23)

Kiểm lesson theo `review-narron-episode`: `pair_status.py`, đối chiếu từng mục với file bài, mức khẳng định NS, bảng và hình, việc giao nghe, so với podcast. Podcast đã thu và đăng nên không chấm lại.

**Kết quả lần đầu: chưa đạt.** Ba chỗ, đã sửa cả ba:

| Hàng | Vấn đề | Đã sửa thành |
| --- | --- | --- |
| 6 | "That learner says, do not…" đổi lời "I think" của một người thành mệnh lệnh | "That learner thinks you should not start with a long conversation." (bảng gạch chéo khi nói "should not") |
| 23 | "That is fine" khi trễ: trái với hàng 11–12 (lệch nhịp là jumbled mess) và với podcast (trễ là lỗi nhịp) | "Good. Were you a little late? Try again. Start with my first word. Get ready." |
| 26 | Bảng viết `not the same for everybody`, lời không nói cụm đó | `does not work the same for everybody` |

**Sau khi sửa: đạt** (kịch bản). `pair_status.py NS-02`: viết có, liên kết đạt. Chưa thu audio nên không có dòng nào phải thu lại. Narron chưa duyệt.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-02 | Khung NS bảo người xem "copy" trong `[pause]`, nhưng shadowing là nói cùng lúc. Đã đặt pause trước câu mẫu để chuẩn bị | `narron-episode`, spec CAP-4 |
| NS-02 | Podcast có trước có thể không có câu nào nguyên văn từ file bài để làm câu chung | `narron-episode` |
| NS-02 | Lời khen sau lượt nói theo không được bảo lỗi mà bài vừa dạy là "không sao" | `narron-episode` |
| NS-02 | Lời "I think" của một người không đổi thành câu mệnh lệnh | `narron-episode` |
| NS-02 | Cụm viết trên bảng phải là chữ liền nhau trong lời nói | `narron-episode` |
