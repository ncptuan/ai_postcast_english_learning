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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng khung NS lúc đó. Dưới đây là so với khung NS và với câu hỏi "xem xong, ngày mai người học làm được gì".

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 15 mục: 10 đủ, 4 lướt, 1 thiếu.

Xem xong, người học biết ba bước "chọn đoạn ngắn, lặp, quay lại" và đã nói theo một câu hai lần. Chưa biết đoạn của mình nên dài chừng nào, tự lặp bằng cách nào, ngày mai lặp mấy lần.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| vấn đề | Video dài thì chỉ luyện được vài câu | spec "Một bài, nanigashinanashi" | đủ | 1, 7: "could practice only a few sentences" |
| vấn đề | Dừng sau từng câu thì phiền | như trên | đủ | 8: "a bit of a hassle, something annoying to do" |
| ý chính | Chọn một đoạn ngắn, lặp, quay lại | spec "Lặp một khúc ngắn" | đủ | 4, 26; ví dụ 17–24 |
| ý chính | "Đoạn ngắn" là gì, dài chừng nào | spec, cùng mục và "Ba chỗ số" | lướt | 5: "A piece you can hear again and again"; 6: 30 giây; 11: 2–3 phút; 18: một câu. Không câu nào nối bốn thứ này lại |
| các bước làm | Lấy đoạn từ đâu, cắt thế nào | spec, bình luận sergiu_spokn | lướt | 6: "One person cut a podcast into pieces of thirty seconds". Không bảo người xem làm |
| các bước làm | Lặp bằng cách nào với đoạn của mình | spec, mục 5 bài note.com | lướt | 9: "listens… and practices it"; 10: "go on top of the audio"; 21 chỉ nói cho câu mẫu; 25: "keep repeating it" |
| các bước làm | Lặp mấy lần, đến khi nào | spec, bảng "Việc đã in" | lướt | 9: "at least ten times"; 10; 11: "five times". Đều là lời người khác; 15–16 gạt đi mà không đưa cách bắt đầu |
| ý chính | Đoạn ngắn nhiều lần hơn đoạn dài một lần (ý một người) | spec, mục mẹo | đủ | 11–12: "Two to three minutes, five times… more effective than thirty minutes, one time" |
| các bước làm | Quay lại cùng đoạn đó nhiều ngày | spec, mục mẹo | đủ | 13–14, 25: "come back to it tomorrow" |
| làm mẫu | Narron nói một câu ngắn, hai lần | spec "Đoạn tiếng trong tập" | đủ | 17–20 |
| người xem làm | Hai lượt nói cùng, có khoảng chuẩn bị | lesson contract; pair.md | đủ | 21–24; 25: "If you get stuck, say the sentence again" |
| người xem làm | Một điều để nghe trong podcast | pair.md "Việc giao nghe" | đủ | 27–28: "How far does Marta get?" |
| khi nào không đúng | Đây là lời từng người, không phải một quy tắc | spec "Ba chỗ số không thành một quy tắc" | đủ | 3, 15: "These numbers do not make one rule" |
| hay hiểu sai | Không cộng các con số, không cần làm hết | spec, cùng mục | đủ | 16 |
| hay hiểu sai | "Hassle" không có nghĩa là cấm dừng | spec "Chỗ dạy sai nếu trộn" | thiếu | Câu 8 dừng ở cảm giác của một người. Không câu nào trong 1–29 nói vẫn được dừng |

Để ngoài: ghi chỗ nghe được rồi đối chiếu script (NS-01), nói chồng và liều một buổi (NS-02), đuổi 0,5 giây (NS-03), đo phát âm và độ trôi chảy (NS-05, NS-06), chọn tài liệu (NS-07).

**Làm người xem:** sau câu cuối, mình ghi được: "Mai mình chọn một đoạn ngắn, lặp lại, rồi hôm sau quay lại." Mình không ghi được: đoạn một câu, 30 giây hay 3 phút; bật audio rồi nói đè lên hay nghe xong mới nói; mấy lần thì đủ cho hôm nay.

**Nói về nghiên cứu hay về người xem:** câu 3 và 6–15 kể người khác làm gì (chừng 0:16–0:23 và 0:34–1:47, hơn một phần ba bài). Câu bảo người xem làm: 4, 5, 16, 17, 19, 21, 23, 25, 26, phần lớn nằm sau 1:48 hoặc là tên ba bước. Trong phần bước hai và bước ba, không câu nào nói với "you".

**Từ khó, chưa giải thích:** "at a time" (6), "naturally go on top of" (10), "effective" (12), "several", "material" (13), "in a row" (14), "get stuck" (25), "How far does Marta get?" (28). "a bit of a hassle" đã giải thích tốt (8).

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 1 | "There is a lot to hear, but you can practice only a few sentences." | Mạnh hơn spec: đây là chuyện một người với video 10–15 phút, câu này nói thành chuyện của mọi người xem | "There is a lot to hear, but maybe you practice only a few sentences." |
| 8 | "The other choice was to stop after every sentence." | "The other choice" không rõ là khác với cái gì | "Or they had to stop after every sentence." |
| 10 | "…until their own voice can naturally go on top of the audio." | Gượng, A2 khó hiểu "go on top of" | "The writer practices until they can say it easily with the audio, at the same time." |
| 11 | "Two to three minutes, five times." | Thiếu động từ. Ngay sau "30 giây" là "đoạn ngắn" (5–6), giờ 2–3 phút cũng là "ngắn", người học không biết theo số nào | "For example, the writer plays two or three minutes of audio five times." |
| 12 | "…more effective than thirty minutes, one time." | Khó hiểu; "effective" khó | "The writer says this works better than thirty minutes of audio, one time." |
| 14 | "The writer says to use the same text for three days in a row." | Bỏ vế so sánh của spec ("than once a day") nên nghe như lệnh. Đột nhiên đổi từ audio sang "text" | "The writer likes the same text for three days, one day after another. For this writer, that is better than once a day." |
| 15–16 | "These numbers do not make one rule. Do not add them together." | Giọng của đặc tả, người xem không định cộng gì. Liệt kê sót 2–3 phút và 3 ngày | "Different people use different numbers. You do not need to do them all." |
| 19 | "Hear the two parts." | Không nói hai phần là gì; chỉ nhìn bảng mới đoán được | "Part one: Your hat is dry. Part two: so please stay home till I get there." |
| 27 | "Marta has that sentence about a hat to say on the phone." | Không tự nhiên | "Marta needs to say this sentence to her dad on the phone." |
| 28 | "How far does Marta get?" | Thành ngữ, A2 khó hiểu | "Listen. Which word does Marta stop at?" |

### Ví dụ và phần tự làm

- Một câu ví dụ duy nhất, "Your hat is dry, so please stay home till I get there.", đọc bốn lần (18, 20, 22, 24). Một tình huống.
- Lấy nguyên từ podcast. Lý do có cái mũ chỉ đến ở câu 27, sau khi người xem đã nói xong, nên người không nghe podcast thấy câu này lạ.
- Một câu mẫu là đúng khuôn bài NS, không cần thêm câu; cần một lời đặt tình huống trước câu 18.

### Hình trên bảng

17 trong 34 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:23–0:26,8; 2:45–2:48,7 | Danh sách ba bước bị lau ngay khi viết xong bước 3, cả ở đầu bài lẫn tổng kết | Giữ ba bước ở góc bảng suốt bài |
| 1:05–1:07 | "at least ten times" đứng 0,4 giây | Viết sớm, giữ hết câu 10 |
| 1:18–1:46 | Các con số (2–3 phút × 5, 30 phút × 1, ba ngày) lên rồi bị lau lần lượt | Một bảng nhỏ: ai, dài bao nhiêu, mấy lần |
| 2:07–2:18 | Chữ "dry," có hai lớp phấn lệch nhau, khó đọc suốt 10 giây. Lớp vàng thiếu dấu phẩy nên không trùng lớp trắng | Viết "dry," ở lớp vàng |

### Nên thêm hoặc đổi

1. **Bước hai phải là việc của người xem.** Thiếu cách lặp và số lần để bắt đầu; không có thì mai họ không làm được. Thêm sau câu 10 hoặc trước câu 17: "Here is what you can do. Play your piece. Say it with the speaker. Try it five times. Stop when it feels easy." Nói rõ đây là cách để thử, không phải quy tắc.
2. **Nói đoạn ngắn dài chừng nào.** Hiện có 30 giây, 2–3 phút và một câu mà không nối với nhau. Thêm sau câu 5: "Start very small. One sentence is fine. Later, try thirty seconds, from a podcast or a video."
3. **Vẫn được dừng.** Sau câu 8 người học dễ nghĩ dừng video là sai. Thêm: "That is how this person felt. You can still stop the video if you need to."
4. **Đặt tình huống cho câu mẫu**, trước câu 18: "Imagine this. Your dad is waiting for his hat. You call him."
5. **Gọn và dễ hoá phần kể lại** (6–16): sửa câu 8, 10, 11, 12, 14, 15–16 như bảng ở phần "Câu nên sửa", để bớt giọng báo cáo.
6. **Kết bằng một việc cho ngày mai**, sau câu 25: "Tomorrow, pick one sentence you need. Say it five times. The next day, say it again." Và giải nghĩa: "Get stuck means you cannot go on."
7. **Sửa bảng** theo phần "Hình trên bảng", trước hết là giữ được ba bước.

### Cần chốt

- "Năm lần" là con số của một người viết. Bạn chọn có đưa ra một số để thử hay không. Đề xuất: có, nói rõ "this is a start, not a rule".

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại lesson từ câu 1. Podcast không đổi một chữ. Chưa thu tiếng, chưa dựng bảng; audio, mốc từ, bảng và gói đăng cũ thuộc lời cũ.

### Phần → lượt

Số lượt là số dòng trong `lesson.md`.

| Phần | Lượt | Người xem có gì sau phần này |
| --- | --- | --- |
| 1. Chỗ hay vướng | 1–4 | Nhận ra mình: video dài, dừng từng câu thì phiền; vẫn được dừng |
| 2. Cách làm | 5–15 | Ba bước; đoạn một câu, sau này 30 giây; nói cùng người nói; bắt đầu năm lần; bị tắc thì nói lại; 12–14 là ba lượt kể lời người viết |
| 3. Làm mẫu | 16–22 | Câu cái mũ có tình huống, hai phần, nghĩa "till I get there" |
| 4. Người xem làm | 23–34 | Bước 1 (câu mới), bước 2 (ba lượt nói cùng), bước 3 (quay lại câu cái mũ); bốn lần lặng |
| 5. Ngày mai | 35–40 | Lấy gì, dài bao nhiêu, năm lần một ngày, ba ngày, ngày thứ ba nghe gì |
| 6. Nối sang podcast | 41–44 | Ba bước, một câu quy tắc, một điều để nghe |

### "Nên thêm hoặc đổi"

| Mục | Đã làm |
| --- | --- |
| 1. Bước hai là việc của người xem | Lượt 8–10: phát, nói cùng, thử năm lần, "a start, not a rule" |
| 2. Đoạn dài chừng nào | Lượt 6–7: một câu, sau này ba mươi giây |
| 3. Vẫn được dừng | Lượt 4 |
| 4. Tình huống cho câu mẫu | Lượt 16 |
| 5. Gọn phần kể lại | Còn ba lượt (12–14) và một câu chốt (15). Bỏ lời người cắt podcast; giữ con số 30 giây như lời khuyên. Bỏ vế "than once a day" |
| 6. Việc cho ngày mai | Lượt 35–40, có giải nghĩa "get stuck" ở lượt 10 |
| 7. Bảng | Ba bước đứng ở góc đến hết phần 4; các số thành một bảng nhỏ. Lỗi hai lớp chữ "dry," để người dựng bảng kiểm |

"Cần chốt": đưa ra năm lần làm chỗ bắt đầu, nói rõ không phải quy tắc; ghi trong spec, mục `## Lời hướng dẫn của Narron cho lesson`.

### Khác

- Câu hỏi podcast đổi lời cho dễ: "Which word does she stop at?" (vẫn là việc nghe cũ).
- Câu mới cho người xem: "I'm running late, so please start without me."
- Tiêu đề lesson đổi trong `pair.md`: "…| Pick, repeat, come back |…". Gói đăng cũ còn tiêu đề và lời cũ.
- Số từ: khoảng 648 (đếm bằng `wc`, không tính thẻ và dòng nghỉ), 44 lượt.
- Nguồn mở trong lần này: không có; dùng nguồn đã ghi trong spec.
- Chỗ trống: `auto/gaps.md` (số lần, độ dài, cách biết là được cho người mới đều là lời khuyên của Narron).
- Chưa kiểm: thời lượng, khoảng chuẩn bị 2 giây, người học A2 thử, bảng.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 24 | Now step two. Say it with me, at the same time. Get ready. | Đếm 3-2-1 để người xem vào đúng lúc |
| 25 | Three, two, one. I'm running late, so please start without me. | Đếm và câu mẫu nằm liền trong một lượt |
| 31 | Step three, come back to it. Remember the sentence about the hat? Say it with me. Get ready. | Nhắc lại câu cũ rồi mới đếm |

Phần kể nghiên cứu rút còn hai lượt; cả bài còn 42 lượt.

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` viết mới cho kịch bản mới: 142 op, 35 bảng mỗi khổ; `check` sạch, `visuals` và `pack` đạt. Viết lại upload.md, post.md, caption.md.
- Khác cột Bảng: dòng 4 không khoanh `one short piece` (lau bảng, viết câu `You can still stop`); dòng 17 không ghi số `1`, `2`, chỉ gạch dưới hai phần và viết `two parts`.
- Dòng 12 bỏ câu hỏi `How many times` cho đỡ chật; dòng 25–29 viết `Three, two, one` thay cho `3 2 1`; dòng 30 chỉ viết `only the first part`.
- "Tomorrow": mục 1 nằm ở đầu đề `Tomorrow: one sentence` để đủ sáu hàng.
- Hình: không thiếu; `hat` chỉ có màu trắng hoặc vàng, không có mũ đỏ.
- Xem lại ảnh bảng (2026-12-26): `One sentence`, `Your turn` đã vàng.
