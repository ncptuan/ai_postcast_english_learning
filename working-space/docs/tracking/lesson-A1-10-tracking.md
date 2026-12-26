# Tracking: lesson A1-10

## Bước 1. Kịch bản (2026-12-23) — đã viết, chờ Narron duyệt

### Tài liệu đã đọc

`spec-lesson-video/SPEC.md`, `lesson_plan/beginning_to_c2/A1-10.md`, `dialogue/episodes/A1-10.txt` (chỉ đọc), `conversations/A1-10/guest_into.md`, `chanel_management/youtube/A1-10/upload.md` nếu có, mẫu A1-05 (`pair.md`, `lesson.md`, tracking), `figures.js`.

### Việc đã làm

Viết `pair.md`, `lesson.md`, sinh `A1-10-lesson.txt` từ bảng, đối chiếu từng mục với file bài, chạy `pair_status.py`. 28 lượt, 437 từ (yêu cầu 400–550). Câu chung: cả ba là exponent A1 đặc tả khoá, podcast nói nguyên văn.

### Đối chiếu: thiếu hoặc sai

| File bài nói | Kịch bản thiếu | Đã sửa |
| --- | --- | --- |
| going to + nơi chốn là go + to, không phải be going to | Câu chuyện nói `If you say only a place, people think a trip`, dễ thành luật | Lesson chỉ nói về cấu tạo (hành động hay nơi chốn), không nói người nghe hiểu thế nào |
| Khẳng định đủ am/is/are | Ba exponent không có `I am` hay `she is` khẳng định | Lượt 9 nêu `I am`, `she is` mà không bịa câu |


### Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| Dự đoán, mệnh lệnh, gonna, was/were going to, will | Đặc tả không dạy |
| Hiện tại tiếp diễn cho tương lai | Tập A2-01. Lesson chỉ nói câu với nơi chốn không phải dạng đang dạy |
| Câu trả lời ngắn Yes, I am / No, she isn't; câu hỏi What | Đặc tả còn mở |
| My wife and I were on vacation in California; We thought we'd go to France | Câu của vacation, summer, không phải be going to; lesson không có phần từ vựng |
| I'm going to buy a new car…; hai câu go on holiday / to Spain | Ngoài ba điểm |

### Chưa kiểm

Chưa thu audio, chưa dựng bảng, chưa có người học thử. `I'm not going to read that book` và `Is she going to have pizza for dinner?` chỉ một nguồn (trang Kids). Podcast A1-10 chưa có `upload.md`; tiêu đề đặt trong `pair.md`, `narron-thumbnail` lấy từ đó.

## Bài học cho workflow

| Từ | Bài học |
| --- | --- |
| Bước 1 | Ý kiến nhân vật trong chuyện (`only a place` nghĩa là đi chơi) không được thành luật của lesson |

## Review (2026-12-23) — đạt sau khi sửa

Đã kiểm: `pair_status.py` (liên kết đạt), 9 mục của `references/lesson.md`, ba câu hỏi thử (trả lời được từ bài), đọc bằng TTS (không có chữ số hay từ đọc hai cách). Đáp án podcast không có trong lesson; gloss hai bên không chỏi.

| Lượt | Vấn đề | Đã sửa thành |
| --- | --- | --- |
| 6 | `The pizza is a plan`: dễ mà sai | `So this is our plan for this evening.` |
| 9 | Thiếu `you are` (lượt 16 dùng) và `he is` | `I am. You are. He is. She is. We are. They are.` |
| 25 | `Put not in the middle`: không rõ chỗ | `To say no, put not after am, is, or are. To ask, start with am, is, or are.` |
| 27 | Bảng viết câu Narron không nói | Bảng viết `What is it?` |

Còn để Narron: duyệt kịch bản; hai câu chỉ có một nguồn (trang Kids) ở lượt 15 và 17.

## Bài học cho workflow (thêm)

| Từ | Bài học |
| --- | --- |
| Review | Đối chiếu cột Bảng với lời cùng lượt trước khi giao: câu hỏi nghe trên bảng phải đúng chữ được nói |

## Sửa sau review (2026-12-24)

Đổi lời lượt 17, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 12 mục: 6 đủ, 3 lướt, 3 thiếu.

Xem xong, người học nói được một kế hoạch với we / they, câu phủ định với I'm not và câu hỏi với Are you / Is she. Không trả lời được câu hỏi đó, không hỏi được "bạn định làm gì", chưa nghe câu khẳng định nào với I, he, she.

Phần tự làm: 3/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| dạng | Khẳng định: am/is/are + going to + động từ | bảng nguồn C A1 74; spec "Bảng be going to" | đủ | Câu 3 "use am, is, or are, then going to, then the simple verb"; câu 5 "We are going to make a pizza this evening." |
| dạng | be đổi theo chủ ngữ: I, he, she, it, tên người | spec "Bảng be going to" [5] [11] | lướt | Câu 9 chỉ đọc "I am. You are. He is. She is...". Không có "it", không có danh từ làm chủ ngữ, không có câu khẳng định với I, he, she |
| dạng | Rút gọn: I'm, he's, she's, we're, they're, isn't, aren't | spec, bảng dạng, dòng Phủ định [11] | lướt | Câu 7 giải thích "They're is short for they are"; câu 8 "we're"; câu 15 "I'm" không giải thích. Không có he's, she's, isn't, aren't |
| dạng | Phủ định: not sau am/is/are | spec [5] [11] | đủ | Câu 15 "put not after am, is, or are. I'm not going to read that book." |
| dạng | Câu hỏi yes/no | bảng nguồn C A1 74 | đủ | Câu 16 "Are you going to study this weekend?"; câu 17 "Is she going to have pizza for dinner?" |
| dạng | Trả lời ngắn: Yes, I am. No, I'm not. | spec [11] (một nguồn) | thiếu | Đã tìm, không có |
| dạng | Hỏi "What are you going to do?" | spec [9] [11] | thiếu | Đã tìm, không có "What are you going to..." |
| cách tạo | Động từ sau going to giữ nguyên, không thêm -s, -ing | spec [4] [5] | đủ | Câu 14 "The action stays in its simple form"; câu 21–22 "Visit, or visits?" |
| dùng khi | Kế hoạch đã quyết trước lúc nói | spec [4] [9] | đủ | Câu 4 "something you decided before you speak"; câu 6 "our plan for this evening" |
| dấu hiệu | Từ chỉ thời gian: tonight, tomorrow, this weekend, next week | bảng nguồn (ví dụ A1, A2); spec [2] [11] [12] | lướt | Chỉ nằm trong ví dụ: câu 5 "this evening", câu 7 "tomorrow", câu 8 "This weekend". Không được chỉ ra là từ đi kèm kế hoạch |
| không dùng khi | going to + nơi chốn không phải dạng này (là động từ go) | spec "Chỗ dạy sai nếu trộn dạng" [5] [9] | đủ | Câu 12 "In going to London, there is no action after to. It is go, and then a place." |
| lỗi hay gặp | Bỏ mất am/is/are ("I going to...") | spec "Bảng be going to" [11] "Use am, is or are" | thiếu | Câu 3 và 25 nêu công thức, không câu nào cảnh báo lỗi này |

Để ngoài: will so với going to (A2-02); dự đoán (B1-02); hiện tại tiếp diễn cho lịch hẹn (A2-01); was/were going to, gonna (trên bậc).

Thử làm người học: "I'm going to cook rice tonight." (được, nhưng I'm chưa được giải thích) · "I'm not going to watch TV." (được) · "Are you going to work tomorrow?" (được) · trả lời ngắn: phải đoán ("Yes, I am going to"?) · "My brother is going to play football." (phải đoán tên hoặc danh từ đi với is). Nếu muốn nói "đi" đâu đó bằng mẫu này ("I'm going to go home") cũng phải đoán.

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 10 | "After going to, look at the next word. Is it an action, or a place?" | Quá hẹp. Từ kế tiếp có thể là "the", "my", "a" (going to the shops, going to my mother's). "work" vừa là việc vừa là nơi. "be", "have" (câu 17) người A1 khó coi là "action" | "Look after going to. Is there a verb, like visit or make? Or is there a place?" |
| 12 | "In going to London, there is no action after to. It is go, and then a place." | "It is go" khó hiểu khi nghe. Không nói "going to London" là câu đúng, nên người học dễ tưởng là sai | "In I'm going to London, going is the verb go. That sentence is correct too." |
| 13 | "add the action. Visit, make, see, study." | Bốn động từ rời, không gắn với "there" (London): "make" không ghép được | "We're going to visit London. We're going to study in London." |
| 9 | "I am. You are. He is. She is. We are. They are." | Thiếu "it", và không câu nào ghép với going to thành câu | "I'm going to study. She's going to study. They're going to study." |
| 6 | "We, then are, then going to, then make." | Nghe rối | "First we. Then are. Then going to. Then make." |

### Ví dụ và phần tự làm

- Phần dạy (câu 1–17) có 7 câu đầy đủ (câu 5, 7, 8, 15, hai câu ở 16, 17), 6 động từ chính: make, visit, see, read, study, have; khoảng 6 tình huống.
- 4 trong 7 câu lấy từ chuyện podcast (pizza, London, gặp bạn, học cuối tuần).
- Không có câu khẳng định nào với I, he, she. Chủ ngữ khẳng định chỉ có we, they, you.
- Ba câu "Your turn" đều là câu vừa dạy; câu 3 đã có đáp án gần nguyên văn ở câu 16. Người xem không được tự nói kế hoạch của mình.

### Hình trên bảng

11 trong 36 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:58–1:08,5 | "going to" ở trên, "I am. You are…" ở dưới, đọc thành "going to I am"; thiếu it | I am / he, she, it is / you, we, they are, rồi mới tới + going to + verb |
| 1:20–1:30 | "going to visit London." bị lau trước khi "going to London." lên. Đây là ý chính của đoạn | Để hai cụm cạnh nhau tới hết câu 12 |
| 1:52–1:54 | "I'm not going to read that book.", câu phủ định duy nhất, bị lau ngay khi viết xong | Giữ ít nhất 2 giây |
| 1:58–2:03 | "Are you going to study this weekend?" đứng 0,3 giây | Để ba dạng cạnh nhau: She is going to… / She isn't going to… / Is she going to…? |
| 2:54–3:09 | Tổng kết chỉ có "not" và "Am? Is? Are?" | Ba dòng câu mẫu đầy đủ |
| 3:11–3:19 | "real life" to, chiếm bảng | Vẽ luôn người ngồi trước cửa |

### Nên thêm hoặc đổi

1. Thiếu câu khẳng định với I và he/she (người học dùng nhiều nhất để nói về mình và người nhà).
   "I'm going to study tonight. My sister is going to cook. She's going to make soup."
2. Thiếu trả lời ngắn: hỏi được mà không đáp được.
   "Are you going to study this weekend? Yes, I am. Or, no, I'm not. Is she going to cook? No, she isn't."
3. Thiếu câu hỏi "What are you going to do?", câu mở đầu mọi cuộc nói về kế hoạch.
   "What are you going to do tonight? I'm going to watch a film."
4. Thiếu dạng rút gọn he's, she's, isn't, aren't.
   "He is becomes he's. Is not becomes isn't. He isn't going to work tomorrow."
5. Cảnh báo lỗi bỏ am/is/are.
   "Don't say, I going to study. Say, I'm going to study."
6. Chỉ ra từ thời gian.
   "For plans, we often say tonight, tomorrow, this weekend, or next week."
7. Sửa câu 10 và 12 như bảng ở phần "Câu nên sửa"; thêm "I'm going to go home" để người học biết go cũng đứng được sau going to.
8. Đổi một lượt "Your turn" thành nói về mình.
   "What are you going to do tonight? Say, I'm going to..."

### Cần chốt

- Trả lời ngắn và "What are you going to do?": spec đã có một nguồn, chỉ chưa khoá vào bài. Mở ra khi thêm bản đồ.

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại lesson từ dòng 1 theo bản đồ 14 mục. Podcast không đổi một chữ.

### Bản đồ → lượt dạy

| Mục | Phần | Lượt có câu «Phải nói» |
| --- | --- | --- |
| D1 | dạng | 4, 6, 7 |
| D2 | dạng | 8, 9, 10 |
| D3 | dạng | 11, 12 |
| D4 | dạng | 13, 14, 15 |
| D5 | dạng | 16, 18 |
| D6 | dạng | 17, 18 |
| D7 | dạng | 20, 21 |
| C1 | cách tạo | 22, 23 |
| C2 | cách tạo | 24 |
| U1 | dùng khi | 3, 25, 26 |
| S1 | dấu hiệu | 27, 28, 29 |
| N1 | không dùng khi | 30, 31 |
| M1 | lỗi hay gặp | 32 |
| M2 | lỗi hay gặp | 33 |

### Các mục «Nên thêm hoặc đổi»

| Mục | Đã làm |
| --- | --- |
| 1. Khẳng định với I, he/she | Lượt 6, 8, 9, 10; thêm it (cửa hàng) và tên người (Ben) |
| 2. Trả lời ngắn | Lượt 17–19; tự làm số 2 |
| 3. What are you going to do? | Lượt 20–21; tự làm số 4 |
| 4. Rút gọn he's, she's, isn't, aren't | Lượt 11–15 |
| 5. Lỗi bỏ am/is/are | Lượt 32; thêm lỗi «going to cooks» ở lượt 33 |
| 6. Từ chỉ thời gian | Lượt 27–29, cả cuối câu và đầu câu |
| 7. Sửa câu 10 và 12 cũ; going to go | Lượt 30–31 (nơi chốn), lượt 24 (I'm going to go home) |
| 8. Nói về mình | Tự làm số 5 |

Quyết định đã nhận: trả lời ngắn và câu hỏi What vào lesson (spec khoá theo một nguồn đã có); he / she / it và we / they dạy đủ, vì A2-02 chỉ nhắc lại một dòng.

### Số liệu và kiểm

- 866 từ, 48 lượt, 5 câu hỏi.
- Nguồn mở thêm: không. Dùng nguồn đã có trong spec. Không có gap mới.
- `checks.py spec` và `checks.py write` (chỉ lesson): đạt. Liên kết đạt.
- Chưa kiểm: chưa thu audio, chưa dựng bảng, chưa có người học thử. Trả lời ngắn chỉ có một nhà in (LearnEnglish Kids). Nhiều câu là câu `ghép`.
- Audio, mốc chữ, bảng, video lesson cũ thuộc lời cũ. `publish/media/A1-10/lesson/long/upload.md` còn tiêu đề cũ.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 6 | With the word I, use am, like this. I am going to study tonight. | Câu cũ kết bằng I rồi câu sau mở bằng I, nghe dính vào nhau |
| 14 | We can make is not short, too. We say isn't. He isn't going to work tomorrow. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |
| 15 | And for are not, we say aren't. We aren't going to drive. We're going to walk. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |

## Bảng phấn và gói đăng (2026-12-26)

- 203 op, 44 bảng, dựng mới theo lời mới. `check`, `checks.py visuals` và `pack` đạt.
- Thiếu hình: ô tô, chìa khoá kiểu xe buýt gạch chéo (lượt 9), tin nhắn (dùng `ns05_letter`). Không thêm hình hay slot.
- Khác cột Bảng: lượt 7–9 giữ bảng I / you / he cùng câu ví dụ, bỏ đầu mục để hai câu đứng chung; rút gọn chia hai bảng (11, 12).
- Lượt 27 viết từ chỉ thời gian thành hai hàng; lượt 30 bỏ dấu tick (đè chữ). Đầu mục lấy đúng lời Narron, không theo chữ trong cột Bảng.
- Mp4 và srt lesson trong `publish/` còn là bản cũ: phải thu và render lại.
- Xem lại ảnh bảng (2026-12-26): `I'm` ở dòng 11 đã vàng; `going: go` (dòng 31) về giữa bảng; hình cửa hàng to hơn; mọi câu ngắt sau `going to`.
