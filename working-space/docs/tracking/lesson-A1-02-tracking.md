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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 16 mục: 5 đủ, 7 lướt, 4 thiếu.

Xem xong, người học nói được "I play / she plays", câu có don't / doesn't, câu có always, but, because. Chưa hỏi được "Do you…?", chưa đáp được "Yes, I do", chưa biết has / watches / studies, chưa biết khi nào không dùng thì này.

Phần tự làm: 3/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
|---|---|---|---|---|
| dạng | I, you, we, they: động từ giữ nguyên | spec, Bảng hiện tại đơn; bảng nguồn "We go to the beach on Sundays" | lướt | Chỉ có ví dụ với I (câu 1, 4 "I play football every weekend"). Không có câu khẳng định nào mẫu với you, we, they |
| dạng | he, she, it: thêm s | spec, Quy tắc đã khóa | đủ | Câu 9–10 "She never plays football… With he, she, and it, most verbs get an s" |
| dạng | Phủ định don't / doesn't + động từ nguyên mẫu | spec, Quy tắc đã khóa | đủ | Câu 15–18 "I don't like football", "She doesn't have a lot of free time"; câu 24–25 |
| dạng | Câu hỏi yes/no: Do / Does + người + động từ | bảng nguồn "Do you like dancing?"; spec | lướt | Câu 19 "Does she play football on Saturdays?", câu 20, 26–27. Không có câu "Do you…?" nào, không nói Do đi với ai, không nói thứ tự từ |
| dạng | Trả lời ngắn: Yes, I do / No, I don't / Yes, she does | spec, Câu trả lời ngắn | lướt | Chỉ nghe "No, she doesn't" ở câu 19. Không có câu trả lời "Yes" nào |
| dạng | Câu hỏi Where / What / How often + do / does | spec (Câu hỏi và trả lời ngắn; "How often do you go to the cinema?") | lướt | Câu 19 "Where do you live?". Không dạy cách ghép. Không có "How often", là câu hỏi đi cùng trạng từ tần suất |
| cách tạo | -es, -ies, has, does (watches, studies, has) | spec, Quy tắc đã khóa (Cambridge) | thiếu | Chỉ có "goes" (câu 12). Câu 18 dạy "doesn't have" mà chưa bao giờ nói "she has". Spec đã có, bài bỏ |
| cách tạo | Nối ý: and, but, because | bảng nguồn "47 Connecting words" | đủ | Câu 11–12 (and), 13 (because, "say why"), 15–16 (but) |
| dùng khi | Thói quen, việc lặp lại | spec; bảng nguồn "9 habits and routines" | đủ | Câu 3–5 "things that happen again and again" |
| dùng khi | Điều đúng lâu dài (nơi ở, nghề) | spec, Bảng hiện tại đơn | lướt | Câu 3 "things that are true now", không gắn ví dụ. "She lives in Switzerland" (câu 11) không được nói là thuộc loại này |
| dấu hiệu | always, usually, often, sometimes, never: nghĩa và chỗ đứng | bảng nguồn "152"; spec, Trạng từ tần suất | lướt | Câu 6–8 dạy kỹ always. Câu 7 chỉ đọc tên bốn từ kia; usually, often, sometimes không có nghĩa, không có ví dụ; never không được giải thích |
| dấu hiệu | every weekend, on Tuesdays: đứng cuối câu | spec, Trạng từ tần suất | lướt | Chỉ nằm trong ví dụ câu 4, 6, 19 |
| dấu hiệu | Trạng từ đứng sau am / is / are | spec [6][8] "We are never late for work" | thiếu | Câu 7 chỉ nói "before go". Spec đã có, bài bỏ |
| không dùng khi | Việc đang xảy ra lúc này thì dùng am / is / are + -ing | bảng nguồn, mục A1-03 ("mixes them") | thiếu | Không có. Nguyên nhân: spec để hẳn sang A1-03 |
| không dùng khi | Với am / is / are thì không dùng do ("Are you…?") | spec, Quy tắc đã khóa [9] | thiếu | Không có. Spec đã có, bài bỏ |
| lỗi hay gặp | Quên s; "doesn't has"; "plays" sau does; always đứng đầu câu | spec, Chỗ dạy sai nếu trộn dạng | đủ | Câu 8, 14, 18, 20, 22–23. Chưa nhắc lỗi hỏi thiếu do ("Where you live?") |

Thuộc hàng khác hoặc trên bậc: to be (A1-01); cách lập thì tiếp diễn (A1-03); like / love + -ing (A1-11, A2-11); cụm trạng từ dài (A2-15); giờ tàu xe (in ở A2); rarely, seldom (ngoài A1 của spec).

**Thử làm người học.** "I usually drink coffee in the morning" (đoán nghĩa và chỗ của usually) · "I don't drive to work" (được) · "Do you work at the weekend?" (đoán, chưa nghe câu "Do you…?") · "Yes, I do" (không có trong bài) · "My brother has a small shop and he studies at night" (đoán sai dễ thành "haves", "studys").

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
|---|---|---|---|
| 3 | "and for things that are true now" | Dễ hiểu là việc đang làm ngay lúc này, ra "I play now" | "…and for things that are true for a long time. I live in London." |
| 5 | "Football comes back every week." | Không tự nhiên | "I do it every week." |
| 7 | "The word always comes before go." | Quá hẹp: quy tắc là trước động từ chính | "Always comes before the action word: I always go. I always eat." |
| 10 | "One person, and it is not me and not you." | "it" không phải người; nghe khó theo | "He, she, it: one other person or thing. Then play gets an s." |
| 14 | "My job is one thing, like it." | Nghe dễ lẫn với "like" là thích | "My job is one thing, so it takes an S too. My job starts." |
| 16 | "The word but turns the other way." | Không tự nhiên, người A1 khó hiểu | "But joins two different ideas. I like tennis, but I don't like football." |
| 19 | "Many questions use do or does too." | Không nói Do đi với ai, Does đi với ai | "To ask, start with do or does. Do you play? Does she play?" |
| 28 | "With he, she, or it, most verbs get an s." | Thiếu "chỉ ở câu khẳng định", trong khi ngay sau là câu phủ định và câu hỏi | "In a yes sentence, with he, she, or it, most verbs get an s." |

### Ví dụ và phần tự làm

- Khoảng 9 câu mẫu đầy đủ, không kể "I play / She plays" ở câu 1.
- 6 động từ chính: play, go, live, start, like, have. Tình huống nghiêng hẳn về thể thao; ngoài ra chỉ có nơi ở, giờ làm / đi ngủ, thời gian rảnh.
- 6 câu cũng có trong podcast (câu 4, 9, 13, 15, 17, 19 "Does she play football…").
- Cả 3 bài "Your turn" (câu 22–27) dùng lại câu vừa xem, người học chỉ cần nhớ, không phải tự áp dụng.

### Hình trên bảng

9 trong 30 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:47–0:58 | Năm trạng từ nằm chung hai hàng chữ, không thấy từ nào nhiều, từ nào ít | Thang dọc always → never, cạnh bảy ô của tuần |
| 1:11–2:43 | Khẳng định, phủ định, câu hỏi hiện rồi bị lau, không lúc nào cạnh nhau | Bảng sáu ô để yên: I play / I don't play / Do you play? và She plays / She doesn't play / Does she play? |
| 2:02,8 | "I like tennis but I don't like football." bị lau 0,4 giây sau khi viết xong, đúng lúc giải thích but và don't | Giữ câu, viết phần giải thích bên dưới |
| 3:37–3:52 | Tổng kết chỉ có từ rời; "do does" đứng 0,2 giây | Dùng lại bảng sáu ô, thêm dòng always … never |

### Nên thêm hoặc đổi

1. **Câu hỏi "Do you…?" và trả lời ngắn.** Không có nó thì không trò chuyện được.
   "Do you like music? Yes, I do. No, I don't." / "Does he work here? Yes, he does. No, he doesn't."
2. **has, watches, studies.** Người học sẽ nói "she have", "he watchs".
   "Have is special. I have, she has." / "Watch, watches. Study, studies."
3. **Không dùng cho việc đang diễn ra** (một câu, rồi chỉ sang A1-03). Lỗi lẫn hai thì rất phổ biến. Spec cần mở mục này.
   "I play football on Saturdays. For right now, say, I'm playing. That is the next lesson."
4. **Không dùng do với am / is / are.**
   "With am, is, or are, don't use do. Say, Are you tired? Don't say, Do you tired?"
5. **Dạy đủ năm trạng từ,** kèm ví dụ và vị trí sau be.
   "Usually, most days. Often, many times. Sometimes, not often. Never, not one time." / "But after am, is, are: She is always late."
6. **How often.** Câu hỏi tự nhiên nhất đi với trạng từ.
   "How often do you cook? I sometimes cook."
7. **Một câu với we / they.** "We work on Mondays. They live near here. No s."
8. **Đổi ít nhất hai bài "Your turn"** sang câu mới, có một câu hỏi và một câu về đời người xem.
   "He, blank, TV every night. Watch, or watches?" / "Now you. Say one thing you always do."
9. Sửa các câu ở phần "Câu nên sửa" và bảng ở phần "Hình trên bảng".

### Cần chốt

- Trạng từ trong câu phủ định ("I don't usually…"): spec chưa khoá. Muốn dạy thì mở nguồn trước.

## Làm lại theo chuẩn mới (2026-12-26)

Đã thêm bản đồ 19 mục và 23 câu cho lesson vào `spec.md`, viết lại `lesson.md` và txt từ đầu, sửa `pair.md` (ý chính, phần riêng, tiêu đề lesson). Câu chung, việc giao nghe, đáp án, tiêu đề podcast, link giữ nguyên.

### Mục bản đồ → lượt dạy

| Mục | Lượt | Người chỉ nghe các lượt này dùng được không |
| --- | --- | --- |
| D1 I, you, we, they | 4–5 | Được |
| D2 he, she, it + s | 6–7 | Được |
| D3 don't, doesn't | 8–9 | Được |
| D4 Do / Does ...? | 10–11 | Được |
| D5 trả lời ngắn | 12–15 (14–15 đặt bốn dạng cạnh nhau) | Được |
| D6 Where, How often | 16–17 | Được |
| C1 goes, watches, studies, plays | 18–19 | Được, cho các kiểu có ví dụ; không kể đủ đuôi -ss, -sh, -x |
| C2 has, does | 20 | Được |
| C3 and, but, because | 21–23 | Được |
| U1 thói quen | 24–25 | Được |
| U2 đúng lâu dài | 26 | Được |
| S1 năm trạng từ | 27–29 | Được |
| S2 vị trí | 30–33 | Được |
| S3 cụm thời gian cuối câu | 34 | Được |
| N1 đang xảy ra | 35 | Một câu, đúng ý; cách lập tiếp diễn để A1-03 |
| N2 không thêm do | 36–37 | Được |
| L1 quên s, "he have" | 38 | Được |
| L2 "doesn't has", "does she plays" | 39–40 | Được |
| L3 hỏi thiếu do | 41 | Được |

### "Nên thêm hoặc đổi"

| Mục | Đã làm |
| --- | --- |
| 1. Do you…? và trả lời ngắn | Lượt 10–15 |
| 2. has, watches, studies | Lượt 18–20 |
| 3. Không dùng cho việc đang diễn ra | Lượt 35, một ví dụ, chỉ sang bài khác |
| 4. Không do với am / is / are | Lượt 36 |
| 5. Đủ năm trạng từ, vị trí sau be | Lượt 27–32 |
| 6. How often | Lượt 17 |
| 7. Câu với we / they | Lượt 4–5 |
| 8. Đổi bài "Your turn" | Năm câu, câu đáp án đều là câu mới |
| 9. Câu nên sửa và hình trên bảng | Không dùng lại câu nào trong bảng "Câu nên sửa". Cột Bảng có bảng bốn dạng cho I và she, thang năm trạng từ cạnh bảy ô; bảng chưa dựng |

Quyết định: trạng từ trong câu phủ định ("I don't usually…") không vào bản đồ, ghi là chỗ trống. `be` chỉ nói hai việc: không có do / does, và always đứng sau.

Số lượt: 56. Số từ: 920. `pair_status.py map A1-02`: đủ sáu phần. `checks.py spec` và `write --only lesson`: đạt.

Nguồn đã mở ngày 2026-12-26: British Council «Present continuous» (Grammar Reference, thêm vào spec làm [23]), «How often», «Adverbials of time». Các địa chỉ British Council và EF về adverbs of frequency trả 404.

Chỗ trống: xem `auto/gaps.md` (trạng từ trong câu phủ định; thang nghĩa của năm trạng từ là lời giải của Narron; CEFR Table 2).

Chưa kiểm: chưa thu, chưa đo thời lượng, chưa dựng bảng, chưa thử với người học. Câu hỏi phủ định ("Don't you…?") vẫn nằm ở mục "không nằm trong tập này" của spec, không có ID chủ. Các file `audio/`, `video/`, `publish/` còn theo lời cũ.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 1 | A new friend asks, what do you do every day? You know the words. Work, bus, cook. But can you make the sentences? | Mở bằng câu hỏi người học hay gặp |
| 11 | Say do with I, you, we, and they. Say does with he, she, and it. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |
| 21 | Now, how do we join two ideas? The word and adds one more. My sister and I share the work. I cook and she cleans. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |
| 22 | The word but shows a different idea. I like tennis but I don't like football. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |
| 23 | The word because tells why. I go to bed early because my job starts early. | Từ nhỏ đang dạy mà đứng đầu câu thì nghe không ra; đặt nó sau `the word`, `say` |
| 41 | Three. A question needs do or does. Don't say, Where you live? Say, Where do you live? | Câu hỏi có hai từ: do và does |
| 54 | In our podcast, a man called Mateo tells us about his normal week. He talks about his sister, Ana. | Giới thiệu người trong podcast trước khi hỏi về họ |

## Bảng phấn và gói đăng (2026-12-26)

`board.json` viết mới: 253 op, 48 bảng mỗi khổ (theo sheet). `check`, `checks.py visuals` và `pack` đạt; `upload.md`, `post.md`, `caption.md` viết lại theo lời mới. Chưa thu, chưa render video.

Khác cột Bảng: thang trạng từ và bảy ô tô dần → bảng hai cột "từ | nghĩa" (hình `week` không tô được). Không khoanh chữ i, y (gạch dưới cả từ), không mũi tên is → always.
Bỏ TV ở lượt 18 (không còn chỗ), ba ô cuối tuần → ba quả bóng dưới this / next / every, dấu hỏi trên đầu người → chỉ vẽ người. `I ___` → `Start with I.` (bảng chỉ viết chữ được nói). Lượt 12–13 gộp hai câu trả lời ngắn một dòng.
Thiếu hình: bảy ô tuần đánh dấu được; ô cuối tuần. Yếu nhất: bảng bốn dạng I / she (lượt 14–15) ở khổ dọc, chữ nhỏ và có câu xuống dòng.
- Xem lại ảnh bảng (2026-12-26): chữ `works` và dấu tick đặt lại cho không đè hình; chỗ trống ngắn hơn; `My sister and I / share the work.` ngắt đúng nghĩa.
