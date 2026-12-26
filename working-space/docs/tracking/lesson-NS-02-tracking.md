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

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng khung NS lúc đó. Dưới đây là so với khung NS và với câu hỏi "xem xong, ngày mai người học làm được gì".

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 16 mục: 7 đủ, 8 lướt, 1 thiếu.

Xem xong, người học biết chọn đoạn ngắn, bấm play, nói cùng lúc và bắt chước giọng. Dễ hiểu nhầm 5–10 phút là độ dài đoạn audio, và không biết làm gì khi vẫn bị trễ.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| vấn đề | Nói theo audio thì bị trễ, hai giọng chồng nhau | spec "Nói cùng lúc" | đủ | 1 "your voice comes late, and you hear a mess"; 11–12 "two voices that are not in time", "a jumbled mess" |
| vấn đề | "Shadowing" là gì; nơi khác dùng chữ này cho cách nói trễ 1 giây | spec "Chỗ dạy sai nếu trộn" | lướt | 2 "one way of shadowing"; 3 "There are other ways too". Không định nghĩa, không nói cách khác là gì |
| ý chính | Nói đúng lúc audio nói, bắt chước giọng | spec "Nói cùng lúc" | đủ | 9 "speak at the very same time"; 13 "Copy the sound" |
| các bước | Chọn đoạn ngắn, ngắn cỡ nào | spec "Liều ngắn" (nguồn không cho độ dài) | lướt | 5 "a short piece of audio"; 6 "not ... a long conversation". Không có cỡ, không có ví dụ |
| các bước | Nghe trước, biết lời rồi mới nói theo | spec chưa có nguồn cho bước này | lướt | Chỉ thấy trong phần làm mẫu, 17 "Do not speak yet. Just hear the beat". Không nằm trong ba bước |
| các bước | Bắt đầu mỗi từ cùng người nói | ericb100, spec [1] | đủ | 10 "When the speaker starts a word, you start that word" |
| các bước | Bắt chước tone và accent | ericb100 [1] | đủ | 13–14 "mimic the tone and the accent", "Does the voice go up?" |
| các bước | Vẫn trễ thì làm gì | lubrizy, martin_romangette [1] (đoạn ngắn) | lướt | 12 "listen for one beat, not two"; 23 "Start with my first word". Không có cách làm khi tự tập |
| các bước | Tập bao lâu | lubrizy [1] | lướt | 7 "five to ten minutes of focused practice", đặt ngay trong bước "đoạn ngắn" |
| làm mẫu | Narron đọc mẫu một câu ngắn | contract NS | đủ | 18, 20 "Speak along with the speaker, and follow the rhythm" |
| làm mẫu | Chỉ ra giọng lên, xuống ở đâu | ericb100 (tone) | lướt | 19 "Hear where my voice goes up, and where it goes down", không bao giờ nói là ở từ nào |
| người xem làm | Hai lượt nói theo, có khoảng chuẩn bị | contract NS | đủ | 21–24 |
| giới hạn | Ý của một người, không phải ai cũng hợp | spec "Lời chia ý" | đủ | 3, 8, 26 "It does not work the same for everybody" |
| giới hạn | Thấy căng quá thì làm gì tiếp | DJTembo, martin [1] | lướt | 26 "too stressful", rồi dừng, không có việc để làm |
| hay hiểu sai | "Như hát theo" nhưng không phải hát | ericb100 [1] | lướt | 15–16 "almost like singing along", "You are still speaking". Không nói "not singing" |
| hay hiểu sai | 5–10 phút là buổi tập, không phải độ dài đoạn audio | spec "Đoạn tiếng trong tập" | thiếu | Không câu nào phân biệt |

7 đủ, 8 lướt, 1 thiếu.

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 3 | "One learner on a language forum gave this idea." | "this idea" chưa có: chưa ai nói ý gì | "Today's way comes from one learner on a language forum." |
| 5–7 | "Start with a short piece of audio... even five to ten minutes..." | Dễ hiểu là đoạn ngắn = 5–10 phút | Thêm sau 7: "That is your practice time. The clip is much shorter." |
| 5 | "thinks this is the key" | "the key" khó, không rõ chìa khóa của cái gì | "thinks this is very important." |
| 5–8, 12, 15 | "Another learner", "That learner", "The same learner", "The first learner" | Người nghe A2 không theo nổi ai là ai; chuyện đó cũng không giúp họ tập | Gọi một lần "learner A", "learner B", hoặc bỏ bớt ở 6, 7, 12, 15 và giữ câu 8 |
| 11 | "two voices that are not in time" | "not in time" dễ hiểu là "không có thời gian" | "you hear two voices. One is early, and one is late." |
| 12 | "a jumbled mess" | "jumbled" quá khó, không giải thích; câu 1 đã có "mess" | "a big mess" (bỏ "jumbled", hoặc giải thích: "all mixed up") |
| 16 | "You just stay with the voice." | Không rõ ý, không trả lời thẳng câu hát | "Don't sing. Speak, and follow the voice." |
| 13, 25 | "tone and the accent" / "pronunciation and the intonation" | Hai cặp từ khó cho một việc, không từ nào được giải thích | Sau 14: "Intonation means your voice goes up and down." |
| 27 | "practice carefully" | "carefully" không nói là làm gì, lại không thuộc ba bước | Giữ (câu chung với podcast), thêm: "Carefully means: one short clip, again and again." |

Kiểm với spec: không thấy câu nào nói mạnh hơn nguồn. 7 giữ đúng "can be quite effective", 8 và 26 có giới hạn.

Từ khó dùng trước khi giải thích: shadowing (2), forum (3), focused, quite effective (7), off the beat (11, được giải thích ngay), jumbled (12), mimic, tone, accent (13), rhythm (18), pronunciation, intonation (25).

Câu nói về người trên forum: 8 (câu 3, 5, 6, 7, 8, 12, 15, 26). Câu bảo người xem làm gì: khoảng 14. Ba bước vẫn rõ, nhưng đoạn 5–8 gần như chỉ là kể ai nói gì.

### Ví dụ và phần tự làm

Một câu mẫu duy nhất, Narron đọc bốn lần (18, 20, 22, 24). Hai động từ: speak, follow. Không có tình huống đời thường nào.
Câu mẫu là câu dặn cách tập, lấy từ ba câu chung với podcast (`pair.md`), không phải câu người học sẽ nói ngoài đời, và giọng lên xuống của nó khó nghe ra. Chuyện Priya chỉ xuất hiện ở 28–29, không có câu cảm ơn nào được dùng để tập.

### Hình trên bảng

15 trong 32 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:11,7–0:12,5 | Chữ "shadowing", từ chính của bài, bị lau ngay khi viết xong | Giữ qua câu 3 |
| 0:21–0:25; 2:33–2:39 | Danh sách ba bước: bước 3 đứng 0,2 giây, ở tổng kết 0,1 giây | Giữ ba bước ở góc bảng suốt bài |
| 1:47–1:49,5 | Đường lượn sóng chung chung, không khớp với từ nào | Mũi tên lên, xuống ngay trên từ trong câu |
| 1:52, 2:04, 2:16 | Vạch nhịp là một cụm nhỏ dưới câu | Đặt dấu dưới từng từ, sáng theo lời |

### Nên thêm hoặc đổi

1. **Tách độ dài đoạn audio khỏi thời gian tập.** Thiếu thì người học mở đoạn 10 phút và bỏ cuộc. Sau câu 7: "Five to ten minutes is your practice time. It is not the clip. Today, your clip is just one sentence."
2. **Đổi câu mẫu thành câu đời thường, có lên xuống rõ, và chỉ ra chỗ lên xuống.** Người học cần nghe được giọng để bắt chước, và cần câu dùng được. "Thank you for coming. It's so nice to see you!" rồi "My voice goes up on 'so', and down on 'you'." Kiểm lại chỗ lên xuống theo bản thu thật. Câu mẫu hiện tại là câu chung với podcast đã đăng, nên vẫn phải được nói một lần ở câu 25 hoặc 27 để `pair.md` còn khớp.
3. **Nói phải làm gì khi vẫn trễ hoặc thấy căng.** Đây đúng là chỗ vướng nêu ở câu 1. Sau câu 26: "Still late? Take a shorter clip. Play it again. Too stressful? Stop. It is okay to try another way."
4. **Đưa việc nghe trước vào bước hai.** Không ai bắt đầu cùng lúc được với câu chưa nghe. Trước câu 9: "First, listen one time. Then press play again and speak." Spec chưa có nguồn cho lời này: phải nói như cách Narron làm mẫu, không gán cho người trên forum.
5. **Cho tín hiệu bắt đầu ở hai lượt nói.** Sau "Get ready" là 2 giây lặng rồi Narron vào bất ngờ, người xem dễ trễ. Câu 21, 23: "Get ready. Three, two, one."
6. **Rút bớt chuyện ai nói gì ở 5–8, 12, 15**, lấy chỗ cho các câu trên. Ví dụ 6: "Don't start with a long conversation."
7. **Câu nghe trong podcast nên gắn với cách tập.** Câu 29 hỏi về chuyện Arun, không hỏi về cách làm. "In the story, Priya tries a long recording first. Listen. What goes wrong?" Nếu đổi, sửa cả mục "Việc giao nghe" trong `pair.md`.

### Cần chốt

- "Nghe trước một lần": spec chưa có nguồn. Nói như cách Narron làm mẫu, đừng gán cho người trên forum.

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại lesson từ câu 1. Podcast, ba câu chung, tiêu đề và link giữ nguyên. Thêm `## Lời hướng dẫn của Narron cho lesson` vào `spec.md`; phần còn lại của spec không đổi.

### Phần → lượt

| Phần | Lượt | Người học làm được |
| --- | --- | --- |
| 1. Chỗ hay vướng | 1–4 | Nhận ra lỗi bị trễ; biết khác bài nghe, dừng, nói lại |
| 2. Cách làm | 5–15 | Ba bước; clip ngắn; nghe một lần rồi nói cùng lúc; copy giọng |
| 3. Làm mẫu | 16–18 | Nghe câu mẫu, biết giọng lên ở "so", xuống ở "you" |
| 4. Người xem làm | 19–26 | Nghe một lần, rồi ba lượt nói cùng (ba dòng `[pause 1]` sau lượt 21, 23, 25, đứng trước câu mẫu) |
| 5. Ngày mai | 27–33 | Lấy gì, mấy bước, mấy lần, tập bao lâu, biết là được, vẫn trễ hay căng thì làm gì |
| 6. Sang podcast | 34–37 | Nhắc ba bước, nghe một việc |

### Nên thêm hoặc đổi

| Mục | Đã làm |
| --- | --- |
| 1. Độ dài clip khác thời gian tập | Lượt 7 (một hai câu), 29–30 (5–10 phút là thời gian tập) |
| 2. Câu mẫu đời thường | "Thank you for coming. It's so nice to see you!", lượt 16–26. Ba câu chung vẫn được nói (lượt 6, 10, 13) |
| 3. Vẫn trễ hoặc căng | Lượt 32, 33 |
| 4. Nghe trước | Lượt 8. Ghi ở spec là cách của Narron, không gán cho người trên forum |
| 5. Tín hiệu bắt đầu | "Three, two, one." rồi `[pause 1]`, lượt 21, 23, 25 |
| 6. Bớt chuyện ai nói gì | Còn ba lượt: 3, 29, 33. Bỏ "jumbled mess", "the key", "mimic" |
| 7. Việc nghe gắn với cách tập | Đổi sang: Priya nói gì về giọng của mình với bản ghi dài (lượt 35–36). `pair.md` đổi theo |
| Câu nên sửa 11, 16, 25, 27 | "One is early, and one is late"; "don't sing"; giải thích pronunciation, intonation, tone, accent; "carefully" = một clip, lặp lại |

"My advice is, do not start with a long conversation" nay là lời của Narron, không còn là lời thuật lại người trên forum.

### Số liệu, nguồn, chưa kiểm

- 37 lượt, 632 từ (400–650). `checks.py spec` và `write`: đạt.
- Nguồn: chỉ dùng nguồn đã có trong spec. Không mở trang nào. Không thêm khoảng trống mới.
- Chưa kiểm: giọng Voicebox có thật sự lên ở "so" và xuống ở "you" không (nếu không thì sửa lượt 17 và 25); một giây sau "one" có đủ để vào cùng lúc không; thời lượng; người học A2 thử. Audio, mốc từ và `board.json` cũ thuộc lời cũ.
- Hình: `phone`, `beats_*`, `voice_up`, `paper` đã có. Chưa thấy mũi tên chéo đi xuống.

### Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| NS-02 | Bài nói cùng lúc cần tín hiệu đếm trước khoảng lặng ngắn, không chỉ "Get ready" | `narron-episode` |
| NS-02 | Câu mẫu nên là câu đời thường; câu chung là câu dặn cách tập thì để ở phần bước | `narron-episode` |

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 21 | Now say it with me, at the same time. Get ready. | Đếm 3-2-1 để người xem vào đúng lúc |
| 22 | Three, two, one. Thank you for coming. It's so nice to see you! | Đếm và câu mẫu nằm liền trong một lượt |
| 23 | Good try. Were you late? Try again, and start on my first word. Get ready. | Như lượt 21 |
| 24 | Three, two, one. Thank you for coming. It's so nice to see you! | Như lượt 22 |
| 25 | One more. Now copy the voice. Go up on the word so, and come down on the word you. Get ready. | Như lượt 21 |
| 26 | Three, two, one. Thank you for coming. It's so nice to see you! | Như lượt 22 |

## Bảng phấn và gói đăng (2026-12-26)

- `board.json` viết mới: 131 op, khoảng 34 bảng; `check` cả hai khổ đạt (script sinh bảng ở scratchpad).
- Hình còn thiếu: mũi tên đặt ngay trên một từ (dùng `voice_up`/`voice_down` dưới câu, khá nhỏ), hình cái bóng, gõ phấn dưới từng từ.
- Khác cột Bảng: không gõ phấn theo lời; `3 2 1` viết bằng chữ; gạch "sing" bỏ, tô vàng "don't"; bỏ hình lên xuống ở lượt 12 (quá nhỏ).
- Danh sách Tomorrow gộp còn 5 dòng vì ô `do_6` bản ngang đè phụ đề; "copy the voice" còn "3. three times: copy"; bỏ dòng "our podcast" khỏi danh sách cuối.
- Gói đăng: viết lại `upload.md`, `post.md`, `caption.md` theo lời mới, tiêu đề theo `pair.md`.
- Xem lại ảnh bảng (2026-12-26): mũi tên lên giọng, xuống giọng đặt ngay trên chữ; một gạch chéo trước đây không bao giờ hiện vì trùng tên bước, nay đã hiện.
