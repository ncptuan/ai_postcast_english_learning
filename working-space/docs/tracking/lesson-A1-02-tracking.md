# Tracking: lesson A1-02

## Bước 1. Kịch bản (2026-12-23) — viết xong, chờ Narron duyệt

### 1.1. Tài liệu đã đọc

| File | Dùng để |
| --- | --- |
| [A1-02.md](../lesson_plan/beginning_to_c2/A1-02.md) | Đặc tả đã khoá |
| [A1-02.txt](../dialogue/episodes/A1-02.txt), [guest_into.md](../lesson_plan/beginning_to_c2/conversations/A1-02/guest_into.md), `upload.md` của podcast | Podcast đã có, chỉ đọc |
| [spec-lesson-video/SPEC.md](../../_bmad-output/specs/spec-lesson-video/SPEC.md), skill `narron-episode` và `references/lesson.md` | Hợp đồng lesson |
| Bộ A1-05 (`pair.md`, `lesson.md`, txt, tracking), `figures.js`, `pair_status.py` | Mẫu và công cụ |

### 1.2. Việc đã làm

1. Viết [pair.md](../lesson/beginning_to_c2/A1-02/pair.md). Ba câu chung lấy nguyên văn từ podcast.
2. Viết [lesson.md](../lesson/beginning_to_c2/A1-02/lesson.md) và [A1-02-lesson.txt](../dialogue/episodes/A1-02-lesson.txt) từ cùng một danh sách, 31 lượt, 508 từ, ba dòng `[pause 3]`.
3. Đối chiếu từng mục với đặc tả (bảng dưới), sửa lời, chạy lại `pair_status.py`: liên kết đạt.

### 1.3. Đối chiếu với đặc tả

**Chỗ thiếu hoặc sai đã sửa**

| Đặc tả nói | Bản đầu | Đã sửa |
| --- | --- | --- |
| always, ever, never thường không đứng đầu câu | "We don't say, always I go swimming", như cấm hẳn | Lượt 8 thêm "We don't usually start with always" |
| Phần lớn động từ thêm -s; còn có -es, -ies, has | "the verb gets an s", như mọi động từ | Lượt 10, 29 nói "most verbs" |
| I, you, we, they dùng don't | Chỉ nói "Don't means do not" | Lượt 16 thêm "With I, you, we, and they, we say don't" |
| Câu hỏi wh- bắt đầu bằng từ hỏi | "A question can start with do or does" rồi đọc `Where do you live?` | Lượt 19: "Questions use do or does too" |

**Có trong đặc tả, cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Ba từ football, tennis, music như bài từ vựng | Lesson không có phần từ vựng riêng. football, tennis có trong câu; music chỉ ở podcast |
| `What kind of music do you listen to?` | Câu in sẵn, không sinh ra từ công thức |
| -es sau ch, ss, sh, x, zz; study → studies; pay → pays; have → has; do → does | Tối đa ba điểm. Chỉ dạy -s và go → goes |
| Trạng từ sau be (`We are never late for work`) | be thuộc A1-01; giữ một quy tắc vị trí |
| ever, How often | Lesson không dạy câu hỏi tần suất |
| Cụm thời gian đứng cuối câu | Chỉ thấy qua ví dụ |
| Who làm chủ ngữ, không có do | Đã đủ ba điểm; podcast có |
| Trả lời ngắn Yes, I do / Yes, she does | Chỉ có `No, she doesn't` trong lượt 19 |
| Câu hỏi không đảo động từ chính; Does she be | Ngoài ba điểm |
| because of | Đặc tả chỉ dạy because cộng mệnh đề |
| do not / does not đầy đủ | Chỉ nói `do not` một lần |

Câu "We don't say": `always I go swimming`, `my job start`, `she doesn't has`. Hai câu sau không in nguyên trong đặc tả, suy từ quy tắc "he, she, it thêm -s" và "sau doesn't là động từ nguyên mẫu". `my job start` cũng có trong podcast.

### 1.4. Kết quả

| Kiểm tra | Kết quả |
| --- | --- |
| Số lượt, số từ | 31 lượt, 508 từ (yêu cầu 400–550) |
| Ba câu chung có trong cả hai | Đạt |
| Lời lesson không chứa câu đáp án và `goes to work` | Đạt. Lượt 12 dạy `go → goes`, là quy tắc người nghe cần để tìm lỗi |
| `pair_status.py A1-02` | liên kết đạt |

### 1.5. Chưa kiểm, và việc còn mở

- Chưa thu, chưa đo thời lượng, chưa thử ba câu hỏi với người học.
- Bảng cần hình mới: `week`, `ball`, `racket`, `bed`, `person`. Chưa thêm vào `figures.js`.
- Podcast (không sửa): tiêu đề và mô tả trong `upload.md` ghi "Mexican accent", còn `guest_into.md` ghi giọng thu là giọng Mỹ và dặn không gọi là giọng Mexico. Đề xuất: đổi thành "American accent" trước khi đăng.

## Review (2026-12-23, `review-narron-episode`)

Kiểm: `pair_status.py`, đối chiếu từng mục với đặc tả, câu quá rộng, cột Bảng khi tắt tiếng, hình, chữ trên bảng, tự trả lời ba câu hỏi, việc giao nghe, đối chiếu với lời giải trong podcast. Podcast đã thu và đăng, không chấm lại.

| Kiểm tra | Trước khi sửa | Sau khi sửa |
| --- | --- | --- |
| Kịch bản lesson | chưa đạt | đạt |
| Liên kết (kể cả nội dung dạy) | `pair_status.py` đạt, nhưng lượt 19 và 28 trái lời giải `Who ...` không có do của podcast | liên kết đạt, hết trái nhau |

| Lượt (bảng) | Lỗi | Đã sửa thành |
| --- | --- | --- |
| 19 | "Questions use do or does too": sai với câu hỏi who làm chủ ngữ và câu hỏi với be | "Many questions use do or does too." |
| 28 | "To say no, or to ask, use do or does": cùng lỗi | "To say no, use don't or doesn't. Many questions use do or does." Bảng thêm **don't**, **doesn't** |
| 7 | Không nói usually, often, sometimes, never đứng ở đâu | Thêm "in the same place" |

Sau khi sửa: 31 lượt khớp giữa `lesson.md` và txt, 516 từ, `pair_status.py A1-02` liên kết đạt. Ba câu hỏi trả lời được bằng lời trong video: plays, don't, Does. Chưa thử với người học.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Bước 1 | Câu chung phải vừa có nguyên văn trong podcast, vừa do đặc tả khoá. Podcast thường đổi câu (`at seven o'clock` thay `at 7.00`), nên cần nói rõ luật nào thắng | `references/lesson.md` mục 1 |
| Bước 1 | Câu rút gọn cho dễ nghe dễ thành quy tắc quá rộng ("the verb gets an s"). Soát riêng các chữ always, every, the verb | `narron-episode` |
| Bước 1 | Podcast có trước thì tiêu đề giữ nguyên, kể cả khi trái `guest_into.md`; phải báo Narron | `references/lesson.md`, `narron-thumbnail` |
| Review | Câu tóm quy tắc về câu hỏi ("questions use do or does") trái ngoại lệ who làm chủ ngữ mà podcast dạy. Soát câu tổng quát về câu hỏi và phủ định, rồi so với từng stop của podcast | `narron-episode` `references/lesson.md` |

## Sửa sau review (2026-12-24)

Đổi lời lượt 20, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.
