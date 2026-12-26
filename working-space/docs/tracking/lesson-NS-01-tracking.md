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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng khung NS lúc đó. Dưới đây là so với khung NS và với câu hỏi "xem xong, ngày mai người học làm được gì".

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 14 mục: 8 đủ, 3 lướt, 3 thiếu.

Xem xong, người học biết thứ tự nghe và ghi, đối chiếu chữ, rồi mới nhại, và đã nhại một câu hai lần. Chưa biết chọn đoạn nào, làm gì để hiểu từ mới, và chưa được thử ghi chép lần nào.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
|---|---|---|---|---|
| vấn đề | Nhại ngay khi chưa hiểu; đọc thì hiểu mà nghe không theo được | spec "Script, rồi mới nhại" | đủ | 1 "You copy it right away. But you do not know what it means." 13 "You can read the words and understand them, but still not follow the voice." |
| ý chính | Hiểu trước, rồi mới nhại | spec "Thứ tự trước khi nhại" | đủ | 14–16 "So the meaning comes first." |
| ý chính | Shadowing là gì | spec "Câu tập này dùng" | đủ | 17 "imitate and pronounce the English you hear exactly as it is. Say it at the same speed." (từ khó, xem phần "Câu nên sửa") |
| các bước làm | Chọn một đoạn ngắn, theo được, có bản chữ | Trục bài; bước 2 cần script (spec, bảng "không thuộc tập này") | thiếu | Không câu nào. Chỉ có "With your own audio" (26). Nguyên nhân: spec để việc chọn tài liệu cho NS-07 và không khóa độ dài |
| các bước làm | Bước 1: ba loại ghi chép | spec bảng bước | đủ | 5–8, ví dụ "fast", "coffee", "the end" |
| các bước làm | Bước 2: nghe lại, so với chữ | spec bảng bước | lướt | 9 "Listen to the audio again while checking it against the script." Không có ví dụ so âm với chữ |
| các bước làm | Làm gì để hiểu: tìm nghĩa từ mới | spec bảng bước chỉ có "hiểu" và "ghi" | thiếu | 10 "Thoroughly understand the content", 11 "take notes on unknown words". Không nói phải tìm nghĩa. Nguyên nhân: spec không khóa việc này |
| các bước làm | Hiểu chữ rồi mà vẫn không theo được thì làm gì | spec "Script, rồi mới nhại" | lướt | 13 chỉ cảnh báo. 27 "Check the script until you understand the content." |
| các bước làm | Bước 3 với audio của mình: làm từng câu, nghe rồi nói thế nào | spec "Thứ tự trước khi nhại" | lướt | 17 định nghĩa; 26 "Then copy." |
| làm mẫu | Narron đọc một câu ngắn, đưa chữ, giải nghĩa | khung bài NS; pair.md | đủ | 19–21 "Can we meet at the station after work?" |
| người xem làm | Tự thử bước 1 và 2 trên câu mẫu | pair.md "Người xem làm thử ba bước với một câu ngắn" | thiếu | 18 hỏi "What can you hear?" nhưng không có khoảng lặng; sau 19 đưa chữ ngay (20). Narron cũng không làm mẫu ghi chép |
| người xem làm | Nhại hai lượt, có khoảng lặng | khung bài NS | đủ | 23, 25 |
| khi nào không đúng | Đây là cách của một người | spec "Câu tập này dùng" | đủ | 3 "It is one person's way." 15 "The writer says…" |
| hay hiểu sai | Từ chưa biết khác âm không nghe được | spec "Chỗ dạy sai nếu trộn" | đủ | 12 "An unknown word is a word you do not know. A missed sound is something you could not catch." |

Để cho bài khác: nhại cùng lúc (NS-02), độ trễ 0,5 giây (NS-03), số lần lặp và độ dài (NS-04), chọn cả kho tài liệu (NS-07).

Thử làm người xem: ngày mai mình sẽ bật một audio, ghi ba loại, mở bản chữ, ghi từ mới, rồi nhại cùng tốc độ. Mình phải đoán: chọn audio nào và dài bao nhiêu, lấy chữ ở đâu, có tra từ không, nhại từng câu hay cả đoạn.

Nói về nghiên cứu hay về người xem: 3 câu nói về nguồn (3, 4, 15), còn lại phần lớn bảo người xem làm gì. Tỉ lệ này ổn.

Từ khó với A2–B1, dùng trước khi giải thích hoặc không giải thích: "shadowing" (2, đến 17 mới định nghĩa), "notice" (5), "checking it against" (9), "Thoroughly", "content" (10), "whose meaning", "thin effect" (15, giải thích ở 16), "method", "imitate", "pronounce" (17).

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
|---|---|---|---|
| 2 | Today we practice shadowing, after you understand. | Gượng, và "shadowing" chưa được giải nghĩa | Today we practice shadowing. That means copying a voice. But first, you understand it. |
| 10 | Thoroughly understand the content in your head. | Câu khóa trong spec, khó và không cho biết làm gì | Giữ, thêm ngay: That means: know what the message says. Find the meaning of new words. |
| 13–14 | …but still not follow the voice. / Now you know the meaning. Now you can copy the voice. | Vừa cảnh báo "hiểu chữ chưa phải theo được" đã chuyển sang nhại, không nói cách gỡ | Sau 13: So play it again, and look at the words, until you can follow. |
| 17 | Shadowing is a simple practice method where… | Nói như định nghĩa chung, trong khi spec ghi đây là lời người viết thuật lại. Từ khó | The writer says shadowing is simple: you copy the English you hear, just as it is. |
| 22–23 | Here, you say it after me. Listen, then say it like me. | "Here" lạc lõng. Cách làm mẫu là nghe hết câu rồi lặp lại; người xem không biết với audio của mình có làm y vậy không | Your turn. You know the meaning now. Listen to the whole line, then say it after me. |
| 26 | With your own audio, take your time on the first two steps. | "your own audio" dễ hiểu là bản ghi giọng của chính mình | Now try it with a short audio you like. Take your time on steps one and two. |

### Ví dụ và phần tự làm

Một câu mẫu duy nhất ("Can we meet at the station after work?"), một động từ chính (meet), đọc bốn lần.
Ví dụ ghi chép ở bước 1 là ba mẩu rời ("fast", "coffee", "the end"), không có audio hay câu nào đi kèm.
Hai tình huống. Không ví dụ nào lấy từ chuyện podcast; Leila chỉ xuất hiện ở phần nối (28–29).

### Hình trên bảng

11 trong 33 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:22–0:26,4 | Danh sách ba bước, phần cốt lõi, bị lau 0,1 giây sau khi viết xong bước 3 | Giữ ba bước ở góc bảng suốt bài, tô sáng bước đang làm |
| 2:47–2:53,5 | Tổng kết cũng vậy: bước 3 đứng 0,4 giây | Giữ đủ ba dòng ít nhất 2 giây |
| 2:40–2:46 | Nói "the first two steps" mà bảng không có hai bước đó | Viết lại ba bước, gạch dưới bước 1 và 2 |

### Nên thêm hoặc đổi

1. **Cho người xem thử bước 1 và 2.** Hiện họ chỉ thử bước 3. Thêm lặng sau 19, đọc lại một lần, rồi Narron ghi mẫu:
   "Write one word you heard, and one part you missed." [pause 6]
   "I wrote: station. I missed: after work."
2. **Nói chọn đoạn nào.** Trục bài bắt đầu bằng việc này. Thêm trước câu 5:
   "Pick a short audio that has the words too. One message is enough to start." (Lời khuyên của Narron, không gán cho người viết, không nêu số phút; cần thêm vào spec trước.)
3. **Nói làm gì để hiểu.** Không có thì "understand" chỉ là mệnh lệnh. Sau 11:
   "Find the meaning of each new word. Then read the message again." (Cũng cần thêm vào spec.)
4. **Gỡ chỗ "đọc hiểu mà không theo được".** Sau 13: "Play it again and look at the words. Do it until you can follow."
5. **Nói rõ nhại audio của mình thế nào.** Sau 26: "Play one sentence. Stop. Say it the same way. Then play the next one." Đây là cách nghe rồi lặp như ở câu 23–25; đuổi theo sát giọng thuộc NS-03, nên đừng để người xem tưởng chỉ có một cách.
6. **Sửa bảng** ở 0:25, 2:40 và 2:52 (phần "Hình trên bảng").
7. **Đổi các câu 2, 17, 22, 26** như ở phần "Câu nên sửa".

### Cần chốt

- Chọn đoạn nào, tìm nghĩa từ mới, làm từng câu: là lời khuyên của Narron, bài gốc không in. Đưa vào spec với ghi chú đó, đừng gán cho người viết.
- Câu 22–25 là nghe hết câu rồi mới nói, còn shadowing theo bài gốc là đuổi theo sát giọng. Đề xuất: giữ cách làm này và gọi nó là "say it after me".

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại từ câu 1. Podcast và ba câu chung giữ nguyên. Bước ba là "copy the voice"; cách dễ là nghe hết câu, dừng, nói lại (lúc Narron đọc thì gọi là "say it after me"). Nói cùng lúc (NS-02) không dạy.

| Phần | Lượt |
| --- | --- |
| 1. Chỗ sai | 1–2 |
| 2. Cách làm (danh sách ba bước) | 3–4 |
| 2. Bước 1: nghe và ghi | 5–8 |
| 2. Bước 2: đối chiếu chữ, tìm nghĩa | 9–14 |
| 2. Bước 3: copy the voice | 15–17 |
| 3. Narron làm mẫu cả ba bước | 18–23 |
| 4. Người xem làm cả ba bước | 24–33 |
| 5. Tomorrow | 34–37 |
| 6. Sang podcast | 38–41 |

| Nên thêm hoặc đổi | Đã làm |
| --- | --- |
| 1. Cho người xem thử bước 1 và 2 | Lượt 26–29, lặng 8 giây để ghi và 5 giây để đối chiếu, dùng câu chưa nghe trước đó |
| 2. Chọn đoạn nào | Lượt 34: audio ngắn có script, hai hay ba câu, hoặc một đoạn podcast của mình (lời khuyên Narron, đã vào spec) |
| 3. Làm gì để hiểu | Lượt 12–13, 35 (đã vào spec) |
| 4. Đọc hiểu mà không theo được | Lượt 14 |
| 5. Nhại audio của mình thế nào | Lượt 15, 36: từng câu, nghe, dừng, nói, ba lần để bắt đầu |
| 6. Sửa bảng | Cột Bảng: danh sách ba bước đứng đến hết phần 4, tổng kết viết lại đủ ba bước. Chưa dựng bảng |
| 7. Đổi câu 2, 17, 22, 26 cũ | Câu mới ở lượt 2, 16, 30; câu 26 cũ thay bằng phần Tomorrow |

- Số từ: 630. 41 lượt, 5 khoảng lặng.
- Lời kể về bài viết: 3 lượt (3, 16, 17).
- Nguồn mở thêm: không. Chỗ nguồn không in: [auto/gaps.md](../../episodes/scenario/NS-01/auto/gaps.md).
- `checks.py spec` và `write` đạt, liên kết đạt. Đã chạy `pair_status.py record NS-01 lesson write` vì spec đổi.
- Chưa kiểm: audio, thời lượng, khoảng lặng đủ không, bảng, người học A2 thử. Audio, mốc từ, bảng và gói đăng lesson cũ thuộc lời cũ.

## Bảng phấn và gói đăng (2026-12-26)

- 122 op, 30 bảng; hai khổ `check` đạt, `visuals` và `pack` đạt. Ba gói đăng viết lại theo lời mới, tiêu đề giữ nguyên.
- Đề mục không đánh số (tránh lẫn với bước 1–3); phần 2–4 không có `t_head` vì danh sách ba bước chiếm chỗ đó; bảng tổng kết bỏ đề mục để danh sách Ngày mai đứng đủ lâu.
- Ghi chép và "hai vấn đề" viết mỗi dòng một cặp `trái: phải` (slot hai cột đè lên danh sách ở khổ ngang).
- Khác cột Bảng: không vẽ mũi tên, bánh mì, ngôi nhà (hết chỗ), không chạm phấn từng từ ở câu mẫu; chỉ viết chữ Narron có nói (không `meaning first`, `not yet` thành cả câu).
- Thiếu: hình bánh mì + nhà cỡ nhỏ cạnh danh sách, slot hai cột cho bài NS.
