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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng khung NS lúc đó. Dưới đây là so với khung NS và với câu hỏi "xem xong, ngày mai người học làm được gì".

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 15 mục: 10 đủ, 3 lướt, 2 thiếu.

Xem xong, người học biết nghe hết câu rồi mới nói lại bằng giọng mình. Chưa biết phải bấm dừng audio, "bắt chước cách nói" là bắt chước cái gì, và kiểm tra lại mình thế nào.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| vấn đề | Nói chồng lên audio đang chạy | spec, "Nhắc sau khi người nói dừng" [1] | đủ | Câu 1: "your voice goes on top of it" |
| ý chính | Đợi người nói dừng rồi mới nhắc | spec, trục [1] | đủ | Câu 2: "You wait, and then you repeat"; câu 5, 7 |
| ý chính | Đây là một cách, từ một người, còn cách khác | spec, trục [1] | đủ | Câu 3: "The idea comes from one person on a language forum. There are other ways too." |
| các bước làm | Bước 1: chạy một câu, nghe hết | spec [1] | đủ | Câu 6: "play one line, and listen to all of it"; câu 7, 8 |
| các bước làm | Bấm dừng audio sau một câu, để nó không chạy sang câu sau | spec, mục [19] IELTS: "Play one line from the video, pause, then repeat"; mục [4] | **thiếu** | Đã tìm cả 31 câu, không câu nào bảo pause. Câu 6 chỉ nói "play one line" |
| các bước làm | Bước 2: bắt chước "cách nói" gồm những gì (từ, chỗ nhấn, giọng lên xuống) | spec [1]; Cambridge Grammar pronunciation [13] | lướt | Câu 10: "say them the same way"; câu 19: "how my voice moved". Không nói nghe cái gì |
| các bước làm | Bước 3: tắt audio, chỉ còn giọng mình | spec [1] | đủ | Câu 11, 12: "No audio under you. No second voice." |
| các bước làm | Chọn câu để tập: ngắn, nghe hiểu được | spec, "Đoạn tiếng trong tập" (đúng tầm người học). Chọn tài liệu nói chung thuộc NS-07 | lướt | Câu 6: "one line" |
| các bước làm | Nghe lại câu gốc, so, thử lại khi sót chữ | spec ghi [14] "Repeat the practice until…", [19] "as closely as you can", nhưng để ngoài vì không đủ nguồn cho trục | **thiếu** (do spec) | Câu 22 "Try one more time" chỉ là lượt tập trong video; câu 26 (tập một mình) không có nghe lại |
| làm mẫu | Một câu ngắn Narron nói | khung bài NS | đủ | Câu 18: "Can you close the door, please?" |
| người xem làm | Có lượt nhắc, có khoảng lặng | khung bài NS | đủ | Câu 20–25, ba lượt, mỗi lượt lặng 4 giây |
| khi nào không đúng | Audio còn chạy thì không phải cách hôm nay | spec, "Chỗ dạy sai nếu trộn" [1] | đủ | Câu 13 |
| hay hiểu sai | Số giây trễ không phải quy tắc | spec, "Hai con số không thành quy tắc" | đủ | Câu 15, 16: "Today we do not count." |
| hay hiểu sai | Nói đuổi theo audio khác với nhắc sau khi dừng (cách kia thuộc NS-02) | spec [1] [4] | lướt | Câu 3 "other ways", câu 14 "how far you are behind the speaker". Không nói thẳng đó là nói cùng lúc khi audio đang chạy |
| podcast | Một điều để nghe | khung bài NS | đủ | Câu 30: "What slips out before sit?" |

**Thử làm người xem.** Ngày mai tôi mở một video, nghe một câu, đợi hết câu, rồi nói lại y như thế, không để tiếng máy chạy. Làm được phần chính. Nhưng tôi phải tự đoán: bấm pause lúc nào, chọn câu nào, "the same way" là giống chỗ nào, quên chữ thì làm gì.

**Nói về nghiên cứu hay về người xem.** 3 câu thuật lời người khác (3, 14, 15). 18 câu bảo người xem làm gì (4–13, 16, 17, 19, 20, 22, 24, 26, 27). Còn lại: 2 câu mở, 4 câu mẫu, 4 câu podcast. Cân đối ổn.

**Từ khó, dùng trước khi giải nghĩa.** `mimic` (câu 4, đến câu 10 mới gợi nghĩa bằng "the same way", không nối thẳng), `forum` (câu 3), `delay` (câu 14 có giải nghĩa ngay), `makes no sense` (câu 15), `clip` (câu 29), `slips out` (câu 30, không giải nghĩa).

**Độ mạnh của claim.** Câu 3 đúng mức. Câu 15 "People do not agree about it" rộng hơn nguồn một chút: spec chỉ có hai bài trên một thread. Không có claim nào sai hẳn.

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 4 | "Try to mimic." | `mimic` khó, chưa giải nghĩa | "Try to mimic. That means, copy how it sounds." |
| 12 | "No audio under you." | Không tự nhiên, khó hiểu với A2 | "No audio while you speak." |
| 13 | "this is not the step we practice today" | "step" lẫn với ba bước; ý là một cách khác | "If the audio is still playing, that is a different way. Today, stop it first." |
| 14 | "You may also hear about a delay." | Delay của cái gì? Người xem chưa biết có cách nói đuổi | "Some people speak while the audio is playing, a little behind it. We call that gap a delay." |
| 15 | "People do not agree about it. One person says one second. Another person thinks that makes no sense." | "it" và "that" mơ hồ; "People" hơi rộng | "On that forum, one person says, stay one second behind. Another says that does not help." Hoặc bỏ câu 14–16 |
| 29 | "something comes out before the word sit" | "something comes out" khó hiểu | "But Callum says some extra words before the word sit." |
| 30 | "What slips out before sit?" | `slips out` quá khó ở câu giao việc | "What extra words does Callum say before sit?" |

### Ví dụ và phần tự làm

- 1 câu mẫu: "Can you close the door, please?" (câu 18, lặp ở 21, 23, 25).
- 1 động từ chính (close), 1 tình huống (nhờ đóng cửa).
- Không lấy từ podcast; câu 28–30 chỉ giới thiệu chuyện. Lesson đứng được một mình.
- Một câu mẫu là đúng khung bài NS. Có thể thêm một câu thứ hai để người xem tự làm trọn ba bước, nhưng không bắt buộc.

### Hình trên bảng

11 trong 29 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:24–0:29; 2:33–2:37 | Danh sách ba bước bị lau ngay khi viết xong bước 3, cả ở đầu bài lẫn tổng kết | Giữ ba bước ở góc bảng suốt bài |
| 0:40–0:53 | Hai hàng phách không có nhãn, không biết hàng nào là người nói, hàng nào là mình | Ghi speaker và you; thêm chữ pause ở lúc dừng audio |
| 1:28–1:33 | "one second" bị gạch, như thể con số đó sai, trong khi đó là ý của một người | Không gạch, hoặc bỏ cùng câu 14–16 |
| 1:49–1:50 | Chữ "mimic that" viết đè lên hình đường giọng. Máy soi bảng cũng báo, ở cả hai khung | Vẽ đường giọng ngay trên câu, giữ suốt ba lượt nói |

### Nên thêm hoặc đổi

1. **Bấm dừng audio.** Video thật không tự dừng sau một câu; thiếu bước này thì người học lại nói chồng, đúng cái lỗi ở câu 1. Thêm sau câu 6, và ghi `pause` lên bảng:
   "At the end of the line, press pause. Now the audio cannot go on."
2. **Nói rõ "cách nói" là gì**, ngay ở bước 2 và ở câu 19:
   "Listen for two things. Which word is strong? Does the voice go up or down?"
   Sau đó chỉ vào câu mẫu theo đúng bản thu (phải nghe file rồi mới viết chỗ nhấn và hướng giọng).
3. **Tập một mình: nghe lại và thử lại.** Thêm sau câu 26:
   "Play the same line again. Listen for one thing you missed. Then try one more time."
   Spec để ngoài phần này, nên cần thêm vào spec trước, ghi rõ đây là gợi ý luyện tập ([14], [19]) chứ không phải lời người trên forum.
4. **Chọn câu nào.**
   "Choose one short line. Choose a line you understand."
5. **Nối `mimic` với nghĩa** ngay lần đầu (câu 4):
   "Mimic means copy the way it sounds."
6. **Gọn phần delay** (câu 14–16): rút còn một hai câu, nói thẳng đó là cách nói khi audio còn chạy:
   "Some people speak while the audio plays. That is a different way. Today, we wait."

### Cần chốt

- Nghe lại và thử lại: spec để ngoài trục. Đưa vào như gợi ý luyện tập, không gán cho người trên forum.

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại lời bài từ đầu. Không thu, không dựng, không sửa bảng cũ (`board.json`, `words.json` cũ thuộc lời cũ).

### Phần → lượt

| Phần | Lượt | Người xem làm được gì |
| --- | --- | --- |
| 1. Chỗ hay vướng | 1–3 | Nhận ra lỗi nói chồng; biết ý "chờ rồi nói" là của một người, còn cách khác |
| 2. Cách làm | 4–13 | Ba bước; chọn câu; bấm pause; bắt chước chữ, từ nhấn, giọng lên xuống; khác với nói khi audio còn chạy |
| 3. Làm mẫu | 14–17 | Thấy Narron làm một câu |
| 4. Người xem làm | 18–25 | Lượt đầu, lượt bắt chước cách nói, nghe lại, thử lại (4 chỗ lặng) |
| 5. Ngày mai | 26–30 | Lấy gì, mấy câu, mấy bước, mấy lần, biết là được |
| 6. Sang podcast | 31–35 | Câu quy tắc và một điều để nghe |

### Các mục "Nên thêm hoặc đổi"

| Mục | Đã làm |
| --- | --- |
| 1. Bấm dừng audio | Lượt 7, 16, 28 |
| 2. Nói rõ "cách nói" | Lượt 9–10, 20. Không khẳng định câu mẫu nhấn chữ nào hay lên xuống ra sao, vì chưa có bản thu |
| 3. Nghe lại và thử lại | Lượt 22–25, 29. Đưa vào spec, mục "Lời hướng dẫn của Narron cho lesson", không gán cho người trên forum |
| 4. Chọn câu nào | Lượt 6, 27 |
| 5. Nối `mimic` với nghĩa | Lượt 4: "that means copy the sound" |
| 6. Gọn phần delay | Còn một lượt (13), không nhắc số giây |

"Câu nên sửa": không dùng lại câu nào trong đó. Việc giao nghe hỏi "extra words", đáp án không đổi.

### Quyết định cần Narron biết

- Lời giao việc gọi NS-03 là "shadowing chậm hơn giọng đọc một chút" và đề nghị "Start when you hear my second word". **Không làm theo.** `planning.md`, spec, `pair.md` và podcast đều là "nhắc lại sau khi người nói dừng"; trong truyện, bắt đầu chậm một chút khi audio còn chạy chính là lỗi của Callum. Phần "nói rõ lúc bắt đầu" được áp vào cách của bài: "Start after my last word".
- Tiêu đề lesson giữ nguyên.

### Số liệu, nguồn, chưa kiểm

- 524 từ, 35 lượt, 4 dòng `[pause]`. `checks.py spec` và `write` đạt, liên kết đạt.
- Không mở trang web nào mới. Không có gap mới.
- Chưa kiểm: thời lượng, audio, người học A2 thử, bảng.
- Hình chưa thấy trong `figures.js`: không thêm hình bắt buộc; điện thoại (`phone`), hàng phách (`beats_*`), cái bát (`bowl`), mũi tên đã có. Cần xem khi dựng: điện thoại im.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 22 | Now check. My voice goes down at the end. Did you hear it? Listen to the line again, for one more thing you missed. | Chỉ ra một thứ có thật để nghe: giọng xuống ở cuối. **Phải nghe lại khi có bản thu** |
| 32 | Now hear it in a story. In our podcast, a man called Callum wants his dog to sit. He copies a line from a clip, but he talks while the clip is still playing. | Giới thiệu người trong podcast trước khi hỏi về họ |
| 33 | Later, he waits for the clip to finish. But some extra words come out before the word sit. | Câu ngắn hơn |

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` viết mới, 129 op, khoảng 17 bảng; `check` sạch cả hai khổ (giờ từ còn là ước tính), `visuals` và `pack` đạt.
- Lượt 7: ba dòng chữ thay mũi tên play → listen → pause. Lượt 13: không gạch `still playing`, vì Narron nói đó là cách khác, không phải lỗi.
- Lượt 9 không viết câu hỏi (đè phụ đề). Lượt 10 không vẽ mũi tên lên/xuống (đè chữ), mũi tên vẽ ở lượt 20.
- Lượt 30: "Tomorrow" chỉ 5 dòng (dòng thứ sáu đè phụ đề khổ ngang); câu "You wait for the end…" thành một bảng riêng.
- Lượt 31: dùng lại danh sách ba bước cỡ nhỏ (ba dòng `row_` bị xuống dòng).
- Không thiếu hình. `.en.srt` đang có là của lời cũ, làm lại khi render.
- Xem lại ảnh bảng (2026-12-26): `First`, `Then`, `Your turn`, `Callum` đã vàng (máy trước đây bỏ qua chữ hoa); `voice: up or down?` nằm một hàng.
