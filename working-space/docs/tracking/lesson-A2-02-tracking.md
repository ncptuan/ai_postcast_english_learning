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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 15 mục: 7 đủ, 2 lướt, 6 thiếu.

Xem xong, người học chọn được going to cho kế hoạch đã có và I'll cho quyết định tại chỗ hoặc đề nghị giúp. Chưa nói được won't, chưa hỏi được với will, chưa trả lời ngắn, chưa có câu nào với he / she, chưa có lời hứa.

Phần tự làm: 2/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| dạng | am/is/are + going to + động từ nguyên mẫu | spec «Bảng dạng»; bảng nguồn [C] 76 | đủ | 5: "I'm going to phone Mum after dinner." 6: "Am, is, or are. Then going to. Then the action" |
| dạng | he/she/it + is going to | bảng nguồn [C] 74: "He's going to buy a car" | thiếu | Câu 6 chỉ đọc "Am, is, or are". Cả bài không có câu nào với he/she |
| dạng | going to: phủ định và câu hỏi yes/no | spec «Bảng dạng» | đủ | 7: "We're not going to do the race!" 8: "Are you going to study this weekend?" |
| dạng | câu hỏi What are you going to…? | spec «Bảng dạng» | thiếu | Không có |
| dạng | will / 'll + động từ, không có "to" | spec «Bảng dạng» | đủ | 12–13: "I'll. Then the action, with no to." "Don't say, I'll to buy." |
| dạng | won't và Will…? | bảng nguồn [Y] Flyers p.77; spec «Bảng dạng» | thiếu | Không có chữ "won't". Không có câu hỏi nào với will |
| dạng | trả lời ngắn (Yes, I am. / No, I won't.) | bảng nguồn [Y] "short-answer forms"; [K] p.50 | thiếu | Không có |
| dùng khi | going to: đã quyết trước lúc nói | bảng nguồn [C] 76 | đủ | 3, 4, 5, 19–20 |
| dùng khi | will: quyết ngay lúc nói | bảng nguồn [C] 76 | đủ | 10–11: "There's no milk. I'll buy some…" 21–22 |
| dùng khi | will: đề nghị giúp | bảng nguồn [C] 76 | đủ | 14–15: "I'll help you." "Don't worry, I'll do the shopping." |
| dùng khi | will: lời hứa | bảng nguồn [K] p.50; spec «Hai cách nói» | thiếu | Không có |
| dấu hiệu | từ chỉ thời gian đi kèm (tonight, this weekend, on Saturday) | bảng nguồn [C] 74, 76 | lướt | Chỉ nghe trong ví dụ: 5 "after dinner", 8 "this weekend", 9 "after work", 19 "last week … on Saturday" |
| không dùng khi | kế hoạch đã có thì không chuyển sang will | spec «Hai cách nói» (nguồn [6]) | lướt | 3: "Before now, use going to." Không có cặp đối chiếu sai/đúng |
| lỗi hay gặp | "I going to…" (thiếu am) | podcast đang dạy đúng lỗi này; spec «Bảng dạng» | thiếu | Không có |
| lỗi hay gặp | "I'll to buy"; lẫn "I'm going to the shops" với kế hoạch | spec «Dễ tưởng đổi được» | đủ | 9, 13 |

Để ngoài: dự đoán (B1-02 Đoán sẽ, đúng như bảng kế hoạch và spec), hiện tại tiếp diễn cho lịch hẹn (A2-01), câu điều kiện (A2-07), lời nhờ (A2-17), Shall we…? (A2-18), probably/may/might (B1-07, theo spec). Thông báo nhà ga (câu 16–17) là phần thêm của spec, đã dạy, không tính vào bảng.

**Thử làm người học:** "I'm going to cook tonight." viết được. "I'm not going to work on Sunday." viết được. "Are you going to cook?" viết được, nhưng trả lời "Yes, I am." là phải đoán. "My sister is going to study." và "She'll help me." cũng là đoán. "I won't be late." thì không viết được.

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 1 | "Both are about later." | Hơi lạ | "Both talk about the future." |
| 2 | "In this short lesson, you will learn how to choose." | Bài học đã định trước mà lại dùng will, người học thấy trái với câu 3 ("Before now, use going to"). Câu tiếng Anh không sai | "Let's learn how to choose." |
| 18 | "I'll say a sentence with something missing." | Cùng vấn đề: phần luyện tập đã chuẩn bị sẵn | "Listen to a sentence with a missing part. Then you say it." |
| 3 | "Ask one question. When did you decide?" | Quá rộng: câu hỏi này chỉ dùng cho việc mình chọn làm. Thông báo ga (câu 16) đã định từ trước mà vẫn dùng will; lời hứa, dự đoán cũng không theo | "For something you choose to do, ask one question. When did you decide?" |
| 10 | "Nobody planned it." | Dễ hiểu thành "không ai lên kế hoạch cho sự việc" | "You did not plan it." |
| 12 | "In talk, I will gets short. I'll. Then the action, with no to." | "In talk" không tự nhiên; "the action, with no to" khó hiểu | "When we speak, I will becomes I'll. After I'll, say the verb. No to." |
| 17 | "Here, it is not your choice." | Người học khó biết "it" là gì | "Here, nobody is choosing right now. It is information about your train." |
| 21 | "You just saw it now." | Gượng | "You see it right now." |
| 25 | "And news at a station can use will too." | "news … can use will" không tự nhiên | "And station announcements use will, too." |

### Ví dụ và phần tự làm

- Khoảng 11 câu ví dụ khác nhau; 8 động từ chính (buy, phone, do, study, go, help, see, depart); khoảng 8 tình huống.
- Lấy từ podcast: 3 câu chung ("I'm going to phone Mum after dinner.", "I'll help you.", "The train will now depart from Platform 9."), cộng đoạn mời nghe (câu 26–27). Bài không lệ thuộc nhiều vào truyện.
- Chủ ngữ chỉ có I, you, we, the train. Không có he, she, they.

### Hình trên bảng

10 trong 31 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:34–0:58 | Khẳng định, phủ định, câu hỏi của going to lên rồi bị lau; "We're not going to do the race!" đứng 0,1 giây | Một bảng ba dòng giữ hết phần going to |
| 1:24–1:26,5 | "I'll buy some when I go to the shops.", ví dụ chính của will, đứng 0,1 giây | Giữ sang câu 12 |
| 1:34,5–1:37,7 | Gạch cả ba chữ "I'll to buy." trong khi chỉ to sai; câu đúng "I'll buy." đứng 0,3 giây | Chỉ gạch to, câu đúng đứng ít nhất 2 giây |
| 2:58–3:08 | Tổng kết chữ to nhỏ lẫn lộn, không có ví dụ | Hai cột going to / will, mỗi dòng một câu |

### Nên thêm hoặc đổi

1. **won't, Will…? và trả lời ngắn.** Không có thì người học không phủ định, hỏi hay đáp được.
   "To say no with will, say won't. I won't be late. Will you be at home tonight? Yes, I will. No, I won't."
2. **Câu hỏi What và trả lời ngắn của going to.** Đây là câu hỏi về kế hoạch dùng hằng ngày.
   "What are you going to do tonight? Are you going to cook? Yes, I am. No, I'm not."
3. **he, she, they.** Cả bài chưa cho thấy is going to, cũng chưa cho thấy will không đổi theo ngôi.
   "She's going to buy a car. They're going to move. With will, it's the same for everybody. She'll help you."
4. **Lỗi thiếu am/is/are.** Podcast dạy mà lesson không có.
   "Don't say, I going to phone. Say, I'm going to phone."
5. **Lời hứa.** Là việc dùng will rất thường gặp ở A2.
   "We also use will to promise. I'll call you tomorrow. I won't forget."
6. **Sửa câu 3, 2, 18** để quy tắc không bị chính lời Narron làm rối (phần "Câu nên sửa").
7. **Bảng:** bảng dạng đứng cạnh nhau, sửa nét gạch ở câu 13, làm lại tổng kết (phần "Hình trên bảng").
8. **Thêm lượt luyện** cho won't, câu hỏi và he/she, vì ba câu hiện tại chỉ kiểm tra việc chọn going to hay will. Bài đang dài khoảng 3:30, còn chỗ trong khung 3–7 phút.

### Cần chốt

- he / she và "What are you going to do?" là việc của A1-10, nhưng A1-10 hiện cũng chưa dạy. Sửa A1-10 trước thì ở đây chỉ cần nhắc lại một câu.
- Trả lời ngắn: spec ghi "Không dạy". Mở ra khi thêm bản đồ.

## Làm lại theo chuẩn mới (2026-12-26)

Đã làm: thêm bản đồ 17 mục và `## Câu cho lesson` vào `spec.md`, sửa `pair.md` (ý chính, phần riêng, tiêu đề lesson), viết lại `lesson.md` và txt từ dòng 1. Không đụng podcast, câu chung, dòng đáp án, tiêu đề podcast.

### Mục bản đồ → lượt dạy

| Mục | Lượt |
| --- | --- |
| D1 am/is/are + going to, mọi ngôi | 4–6 |
| D2 phủ định | 7 |
| D3 câu hỏi yes/no, trả lời ngắn | 8, 9 |
| D4 câu hỏi What | 10 |
| D5 will, 'll, mọi ngôi | 11, 12 |
| D6 won't, Will…?, trả lời ngắn | 13, 14 |
| C1 động từ giữ dạng đầu | 15, 16 |
| U1 kế hoạch đã quyết | 3, 17, 18 |
| U2 quyết ngay | 2, 19 |
| U3 đề nghị giúp | 20 |
| U4 lời hứa | 21 |
| U5 thông báo ga | 22, 23 |
| S1 từ chỉ thời gian | 24, 25 |
| N1 kế hoạch đã có thì thường không dùng will | 26 |
| L1 thiếu am/is/are | 27 |
| L2 thừa to | 28 |
| L3 I'm going to the shops | 29, 30 |

### «Nên thêm hoặc đổi»

| Mục | Đã làm |
| --- | --- |
| 1. won't, Will…?, trả lời ngắn | Lượt 13, 14. «Yes, I will. / No, I won't.» là câu ghép, ghi ở `auto/gaps.md` |
| 2. Câu hỏi What và trả lời ngắn của going to | Lượt 8–10, có nguồn in [13] |
| 3. he, she, they | Lượt 5, 6, 12; câu thử 1 và 4 |
| 4. Lỗi thiếu am | Lượt 27; câu thử 5 |
| 5. Lời hứa | Lượt 21 |
| 6. Câu 2, 3, 18 cũ | Bỏ. Không còn «you will learn», «I'll say a sentence». Quy tắc hỏi «khi nào quyết» |
| 7. Bảng | Bảng dạng đứng cạnh nhau (lượt 7–9, 13–14), tổng kết hai cột, câu đúng sau lỗi to đứng ít nhất 2 giây |
| 8. Thêm lượt luyện | 5 câu hỏi; câu cuối mỗi đáp án đều là câu mới |

### Số liệu và nguồn

- 45 lượt, 877 từ, 5 khoảng lặng. `checks.py spec` và `checks.py write` đạt; liên kết đạt.
- Đã mở 6 trang: EF «Future with going», EF «Simple future tense», British Council «Questions and negatives», «will and would», LearnEnglish Kids «Going to - plans», «Will - future predictions». Hai trang LearnEnglish Kids được thêm vào đặc tả là [13], [14].
- Hổng: xem `episodes/scenario/A2-02/auto/gaps.md`.
- Hình: dùng hình có sẵn (`train`, `suitcase`, `calendar`…), không cần hình mới.

### Chưa kiểm

- Chưa có người nghe hay đọc duyệt. Chưa thu, chưa dựng; audio, mốc từ và bảng cũ thuộc lời cũ.
- Độ dài tính bằng số từ, chưa đo audio.
- Nội dung trang web đọc qua công cụ tóm lược trang, chưa đọc thẳng HTML.
- Podcast báo «viết đã cũ» chỉ vì `spec.md` đổi; chưa ghi lại dấu cho podcast.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 26 | When do we not use the word will? For a plan from before. Yesterday you chose to phone your friend Louisa, so say, I'm going to call Louisa tonight. | `When not?` cụt; hỏi thành câu đủ |
| 30 | For a plan, put a verb after going to, like this. I'm going to go to the supermarket after work. | Nói rõ động từ đứng sau going to |

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` viết mới cho lời mới: 187 op, 37 bảng mỗi khổ; `check` sạch, `checks.py visuals` và `pack` đạt.
- Dùng sẵn `fridge_empty`, `window` thay cho hộp; không thiếu hình hay slot nào.
- Khác cột Bảng: chia nhỏ bảng ở dòng 8–9, 15–16, 25 vì hết hàng; đầu bảng của năm cách dùng viết "Two:", "Three:"… để không lẫn số với số phần.
- Dòng 37: đáp án viết dưới "I ___" (câu dài, không đè lên chỗ trống). Dòng 40: gạch câu sai sau khi nghỉ, không gạch trước.
- Gói đăng viết lại theo tiêu đề mới. mp4 và srt trong publish vẫn là của lời cũ, cần thu và render lại.
- Xem lại ảnh bảng (2026-12-26): dòng 25 có cái đĩa vừa ăn xong thay hình quá nhỏ; dòng 29 có cửa hàng ra cửa hàng; câu dài ở dòng 30 tách hai hàng; mọi câu ngắt sau `going to`.
