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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 15 mục: 8 đủ, 3 lướt, 4 thiếu.

Xem xong, người học nói được "I'm / We're …ing + mốc giờ" và hỏi "Is Sasha …ing?", "What are you doing …?". **Cả bài không có một câu phủ định nào**, không có trả lời ngắn, không có bảng am / is / are, không nói khi nào đừng dùng.

Phần tự làm: 3/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

BC là trang British Council "Present continuous" (nguồn [3] của spec, mở lại ngày 2026-12-26).

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
|---|---|---|---|---|
| dạng | Khẳng định am/is/are + V-ing + mốc giờ | [C] A2 75; spec "Dạng" | đủ | 3 "Am, is, or are, then a verb ending in ing"; 5 "I'm meeting Jane at 8 o'clock on Saturday"; 9 |
| dạng | I am; he/she/it is; you/we/they are | [K] p.50; BC | lướt | Chỉ 10 "With we, use are", 16 "With my father, use is", 11 "You need am". Không nói gì về you, they, she |
| dạng | Rút gọn I'm, you're, he's, we're | [Y] "including contractions"; BC | lướt | "I'm" ở 5, 7, 12 nhưng không nói I'm = I am. Không có 're, 's |
| dạng | Phủ định: I'm not / isn't / aren't ...ing | [K] p.50; BC | thiếu | Không có câu phủ định nào. "We don't say" ở 11, 23 là báo lỗi |
| dạng | Hỏi yes/no: đảo am/is/are | [C] A2 Questions | đủ | 19 "Is Sasha arriving today?", 20 "Is moves to the front", 31 |
| dạng | Hỏi What are you doing + mốc giờ | spec "Dạng và quy tắc dùng" | đủ | 21, 22, 23 |
| dạng | Trả lời ngắn: Yes, I am. / No, I'm not. | [K] p.50 "Short questions and answers" | thiếu | Không có. Câu 19 hỏi rồi không trả lời |
| cách tạo | Thêm -ing và chính tả (have→having, come→coming) | BC (phần trả lời của đội LearnEnglish) | lướt | 3, 16 "Buying ends in ing". "having" bỏ e mà không nói |
| dùng khi | Việc đã sắp xếp, thường với người khác | spec [4][5] | đủ | 4 "a plan that is arranged, often with another person"; 8 |
| dấu hiệu | tonight, tomorrow, this weekend, on Saturday, at + giờ | spec; [C] | đủ | 14, 5, 12 |
| dấu hiệu | Cùng hình thức với "đang làm"; mốc giờ cho biết là về sau | [K] p.50 "present actions and future meaning" | đủ | 1; 13 "Seeing the dentist sounds like now. Tomorrow moves it to the next day" |
| không dùng khi | Chưa sắp xếp gì (đoán, thời tiết, vừa quyết) thì không dùng | spec [4]; [C] A2 76 | thiếu | Câu 4 chỉ nói dùng khi nào |
| không dùng khi | Giờ tàu xe theo lịch cố định: "The plane lands at six" | [C] A2 "Present simple" | thiếu | Không có. Câu 17 còn dễ làm lẫn (xem phần "Cần chốt") |
| lỗi hay gặp | Quên am/is/are | BC (dạng be + -ing) | đủ | 11 "We don't say: I, meeting Jane. You need am" |
| lỗi hay gặp | Không đảo trong câu hỏi | spec (thứ tự What + be + chủ ngữ) | đủ | 23 "We don't say, what you are doing?" |

Để ngoài: nghĩa đang xảy ra (A1-03); will và going to (A2-02); at/on/in (A2-14); lời mời (A2-19, A2-18); động từ không dùng ở tiếp diễn (spec chưa khóa, ít cần cho kế hoạch).

**Năm câu tôi thử nói về ngày của mình:**
- Có: "I'm having dinner with my friend tonight." Được.
- Không: "I'm not working tomorrow." Phải đoán chỗ đặt "not".
- Hỏi: "Are you meeting Tom on Saturday?" Gần được, chỉ có "Are you ...ing?" viết trên bảng ở câu 31.
- Trả lời ngắn: "Yes, I am." Đoán hoàn toàn.
- He/she: "She's coming on Sunday." Phải đoán: chưa nghe she, chưa nghe 's, chưa biết come bỏ e.

**Chỗ thiếu do spec chưa xong:** phủ định và câu trả lời ngắn (spec "Việc còn mở" mục 1: phủ định mới có một nhà xuất bản, trả lời ngắn không trang nào in). A2 Key Handbook tr. 50 đặt cả hai dạng ở A2, nên bổ sung spec được. Các chỗ thiếu khác (chia chủ ngữ, rút gọn, chính tả -ing, khi nào không dùng) không nằm trong danh sách việc còn mở của spec; đó là lỗi của bài. Riêng "The plane lands at six" thì spec cố ý ghi "Không dạy ở tập này".

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
|---|---|---|---|
| 4 (và 2) | "It is for a plan that is arranged, often with another person." | Cứng; "arranged" khó ở A2 và không được giải nghĩa | "We use it when the plan is already fixed. You know the time, and often another person knows too." |
| 6 | "Where is Jane now? We don't know." | Không giúp gì cho điểm ngữ pháp | "Is the meeting now? No. It is on Saturday." |
| 8 | "That is a plan you can say like this." | Không tự nhiên; "like this" không trỏ vào câu nào | "Then you can say: I'm meeting Jane on Saturday at eight." |
| 17 | "That is a time on a calendar." | Gần như vô nghĩa; chuyến bay lại không phải hẹn "with another person" như câu 4 | Giữ câu "His flight is arriving at seven fifteen" (câu chung với podcast), đổi lời giải thích: "We know the time, so we can plan to meet him." |
| 18 | "Now you can say a plan. Next, ask about a plan." | "say a plan" không tự nhiên | "Now you can talk about your plans. Next, ask about them." |
| 21 | "To ask about the plan, start with what." | Quá rộng: câu 19 vừa hỏi về kế hoạch mà bắt đầu bằng Is | "To ask what someone's plan is, start with What." |
| 31 | "am, is, or are comes before the person" | "the person" không khớp với "his flight" | "...comes before the subject: before you, he, she, or a name." |
| 34 | "Listen for tonight. After I leave, where is Minjun going, and what for?" | Người chỉ xem lesson không biết Narron đang ở nhà Minjun, nên "After I leave" khó hiểu | "In the podcast, listen for this. Where is Minjun going tonight, and why?" |

### Ví dụ và phần tự làm

- 9 câu ví dụ khác nhau (câu 1/5, 9, 12, 15, 17, 19, 21, 32, và câu 29 dạng kể "Sasha is arriving today"); khoảng 6 động từ (meet, have, see, buy, arrive, do) và 6 tình huống (gặp bạn, ăn tối, nha sĩ, mua vé, chuyến đến, hỏi kế hoạch).
- Từ chuyện podcast: câu 15, 17, 32 (đúng ba "câu chung" trong pair.md), cộng phần dẫn 33–34.
- Ba bài luyện đều lặp lại câu vừa dạy (Jane, dinner, Sasha); câu 29 còn cho sẵn "Start with is". Người học chỉ cần nhớ, chưa phải tự làm.

### Hình trên bảng

12 trong 33 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| Cả bài | am / is / are không bao giờ thành bảng | Một bảng để yên: I am / he, she, it is / you, we, they are + meeting; bên cạnh là dạng not |
| 0:57; 1:31–1:36 | Câu mẫu bị lau (0,5 và 0,1 giây), rồi bảng viết mẩu lời dẫn: "we, use are.", "use is.", "Buying ends in ing" | Giữ câu mẫu, gạch chân ngay trên câu |
| 1:48–1:55 | "Is Sasha arriving today?" đứng 0,4 giây rồi thành ba từ rời có số | Giữ câu, đánh số dưới câu, đặt câu khẳng định phía trên để thấy is chuyển chỗ |
| 1:59–2:01 | "What are you doing this weekend?" bị lau ngay khi viết xong | Giữ tới hết câu 23 |
| 2:54–3:04,5 | Tổng kết không có câu mẫu | Ba dòng: có, không, hỏi |

### Nên thêm hoặc đổi

1. **Phủ định** (cần để từ chối, báo mình không đi). "To say no, add not. I'm not working on Saturday. She isn't coming tonight. We aren't having dinner at home."
2. **Câu trả lời ngắn** (được hỏi thì phải đáp được). "Are you coming tonight? Yes, I am. Or: No, I'm not. Is she coming? Yes, she is. No, she isn't."
3. **Bảng chủ ngữ và rút gọn** (để nói được về người khác). "I am, I'm. He is, he's. She is, she's. You are, you're. We're. They're. She's meeting Tom. They're coming on Sunday."
4. **Khi nào không dùng** (để khỏi dùng cho mọi chuyện tương lai). "Use it for a fixed plan. Don't use it for a guess: not 'It is raining tomorrow.' Nobody can arrange the rain."
5. **Chính tả -ing** (để tự tạo từ mới). "Most verbs just add ing: meet, meeting. Drop the E: come, coming; have, having. Some double the last letter: sit, sitting."
6. **Giờ tàu xe**, nếu Narron đồng ý sửa spec. "For a timetable, we often say: The plane lands at six."
7. **Bài luyện mới bằng câu chưa nghe**, có một câu phủ định, một câu trả lời ngắn, một câu với she. "Are you working on Sunday? You are not. Answer." / "She, blank, coming tonight."
8. Sửa các câu ở phần "Câu nên sửa", trước hết câu 17, 21, 34.

Mục 1, 2 cần bổ sung spec.md trước (spec nuôi cả hai sản phẩm).

### Cần chốt

- **Spec A2-01 còn ghi "CHƯA XONG: thiếu nguồn" ở tiêu đề**, trong khi bảng kế hoạch đã là Reviewed. Làm xong spec trước khi viết lại.
- "The plane lands at six" (Core Inventory, A2) và câu chung "His flight is arriving at seven fifteen." đều đúng. Đề xuất: một câu nhắc giờ tàu xe thường dùng present simple.

## Làm lại theo chuẩn mới (2026-12-26)

Đã bổ sung [spec.md](../../episodes/scenario/A2-01/spec.md) (bỏ «CHƯA XONG», thêm bản đồ 16 mục, `## Câu cho lesson`, ba từ flight, ticket, platform), viết lại `lesson.md` và txt từ dòng 1, cập nhật `pair.md`. Podcast không đổi một chữ; ba câu chung và dòng đáp án giữ nguyên.

48 lượt, 798 từ, 5 khoảng lặng. `checks.py spec` và `checks.py write` đều `đạt`.

### Bản đồ → lượt

| Mã | Lượt | Người chỉ nghe các lượt này dùng được? |
| --- | --- | --- |
| D1 | 4, 5 | có |
| D2 | 6, 7 | có |
| D3 | 8, 9 | có |
| D4 | 10 | có |
| D5 | 11, 12 (bảng bốn dạng: 13, 14) | có |
| D6 | 15, 16 | có |
| C1 | 17, 18, 19 | có |
| U1 | 3, 20, 21 | có |
| U2 | 22 | có |
| S1 | 23, 24, 25 | có |
| N1 | 26 | có |
| N2 | 27 | có |
| N3 | 28 | có |
| L1 | 29 | có |
| L2 | 31 | có |
| L3 | 30 | có |

### «Nên thêm hoặc đổi»

| Mục | Đã làm |
| --- | --- |
| 1 Phủ định | Lượt 8, 9 |
| 2 Trả lời ngắn | Lượt 11, 12; câu ghép, ghi ở `auto/gaps.md` |
| 3 Chủ ngữ và rút gọn | Lượt 5, 6, 7 |
| 4 Khi nào không dùng | Lượt 26 (going to, một lượt), 27 (đoán, thời tiết) |
| 5 Chính tả -ing | Lượt 17–19 |
| 6 Giờ tàu xe | Lượt 28, một câu ví dụ, theo quyết định |
| 7 Bài luyện mới | 5 câu, cả 5 đáp án là câu chưa nghe: phủ định, she, trả lời ngắn, câu hỏi, he |
| 8 Câu nên sửa | Không dùng lại câu nào trong bảng |

### Đã quyết (Narron xem khi duyệt)

- Thêm lượt «đoán, thời tiết thì không dùng» với `I think it will rain tomorrow.` (một lượt; will thuộc A2-02).
- Việc giao nghe giữ nguyên ý, viết gọn lại: «Tối nay Minjun đi đâu, và để làm gì?», vì lesson không còn nói «sau khi Narron về».
- Đổi tiêu đề lesson: «Present continuous for future plans: I'm meeting | Yes, no and questions | Narron English Lesson».
- Động từ không dùng ở tiếp diễn chuyển sang A1-03 (nghĩa đang xảy ra).

### Nguồn đã mở

British Council «Present continuous»; EF «Present continuous»; LearnEnglish Teens «Present continuous»; A2 Key Vocabulary List; A2 Key Handbook tr. 49–50. Hai trang về be (EF, Teens) trả 404.

### Còn thiếu, chưa kiểm

- Chỗ thiếu nguồn: [auto/gaps.md](../../episodes/scenario/A2-01/auto/gaps.md).
- Audio, mốc từ, bảng cũ của lesson đã lỗi thời; chưa thu, chưa dựng.
- Chưa chạy `review-narron-episode`; chưa có người duyệt.
- Hình: chỉ dùng hình có sẵn.

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` mới: 187 op, 40 bảng trên 48 dòng; `check` sạch, hai khổ. Không thiếu hình; dùng `pizza` thay `dinner` (hình `dinner` quá nhỏ).
- Khác cột Bảng: dòng 6–7 rút gọn làm bảng riêng (I am → I'm); dòng 13–14 xếp bốn hàng thay hai cột (cột hẹp làm chữ rất nhỏ).
- Dòng 16 không đánh số 1–4: gạch chân vàng lần lượt. Dòng 18–19 không gạch chữ e, không khoanh mm (không có cách), chỉ tô vàng dạng -ing.
- Dòng 23–24 từ chỉ thời gian xếp hàng ngang; dòng 25 lau rồi viết câu riêng. Dòng 17 đầu mục ngắn: `2. the I N G word`.
- Đã viết lại `upload.md`, `post.md`, `caption.md`. Mp4 và srt cũ trong `publish/media/A2-01/lesson/` cần dựng lại.
- Xem lại ảnh bảng (2026-12-26): đồng hồ chỉ đúng 8 giờ (dòng 20) và 6 giờ (dòng 26), trước đó đều chỉ 10 giờ 10.
