# Tracking: lesson A1-12

## Bước 1. Kịch bản (2026-12-23) — chờ Narron duyệt

Đã đọc: [A1-12.md](../lesson_plan/beginning_to_c2/A1-12.md), SPEC lesson, `references/lesson.md`, `A1-12.txt`, scenario, guest_into, A1-05 pair/lesson/tracking. Podcast chỉ đọc.

Đã viết: [pair.md](../lesson/beginning_to_c2/A1-12/pair.md), [lesson.md](../lesson/beginning_to_c2/A1-12/lesson.md), [A1-12-lesson.txt](../dialogue/episodes/A1-12-lesson.txt).

31 lượt, 407 từ, 3 khoảng lặng.

### Đối chiếu lesson với đặc tả

**Thiếu hoặc sai, đã sửa**

| Đặc tả nói | Kịch bản thiếu | Đã sửa |
| --- | --- | --- |
| Quy tắc -er / -est chỉ cho từ một âm tiết | Bản đầu nói "put the before it, and add e s t" như quy tắc chung | Thêm "With these short words" |

**Cố ý không đưa vào lesson**

| Mục | Lý do |
| --- | --- |
| Very trước dạng so sánh | Đặc tả không phát biểu thành quy tắc; lesson chỉ nói very không so sánh |
| more / most, as … as, less, least, much/far + so sánh | Ngoài tập |
| me hay I sau than | Đặc tả không dạy |
| She's taller than Michelle, I am better at writing, Tom is the oldest in the class, She's a very tall girl | Dùng câu ghép cùng mẫu; không thêm tên, old, writing |
| not very + tính từ | Câu mẫu dùng high, không phải từ của tập |
| Scottish mountains, little, big | Ngoài ba từ |

## Chưa kiểm

- tallest, smaller, smallest là dạng suy từ quy tắc (đặc tả ghi độ tin vừa).
- "Very tall" không so sánh: đặc tả ghi phần này dựa trên cách dùng, không phải lệnh cấm.
- Tiêu đề podcast ghi Nigerian accent theo Accent; dòng Giọng thu trong guest_into còn ghi "Chưa chọn", cần Narron nghe audio.
- Chưa có người duyệt. Chưa thu, chưa dựng. Chưa chạy `review-narron-episode`.
- Hình cần thêm: hai người cao thấp, nhóm người, người đứng một mình, hai căn phòng, máy ảnh.

## Bài học cho workflow

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Lesson | Quy tắc hình thái phải kèm phạm vi từ (một âm tiết) | `narron-episode` references/lesson.md |

## Review (2026-12-23, review-narron-episode, chỉ lesson)

Đã kiểm: `pair_status.py`, đối chiếu từng mục file bài, câu sai/câu cấm, bảng khi tắt tiếng, hình, bảng chỉ viết chữ được nói, ba câu hỏi, việc giao nghe, gloss của podcast (chỉ đọc). Podcast không chấm (đã thu).

Kết quả trước khi sửa: lesson chưa đạt. Đã sửa (cả `lesson.md` và txt):

| Lượt | Lỗi | Sửa |
| --- | --- | --- |
| 3 | "puts one next to one" khó hiểu | Taller than compares two. |
| 12 | "these short words ... before it" lệch số | With a short word like tall or small, add e s t, and put the before it. |
| 15 | better không có ví dụ | Thêm câu file bài: I am better at writing. |
| 27 | "for strong, with no comparing" sai tiếng Anh | Very makes a word strong, and it does not compare. |
| 30 | "Where does Ada say is the best place" khó cho A1 | Listen to Ada. Where is the best place for Tom? |

Sau khi sửa: lesson đạt, `liên kết đạt`. Còn chờ Narron duyệt; chưa thu. Vẫn mở: tallest, smallest là dạng suy từ quy tắc; nghe để xác nhận giọng Nigerian của podcast.

| Từ | Bài học | Đưa vào |
| --- | --- | --- |
| Review | Mỗi dạng được nêu (better) cần một câu ví dụ | `narron-episode` references/lesson.md |

## Sửa sau review (2026-12-24)

Đổi lời lượt 15, thu lại các lượt đó, lấy lại `words.json`. Câu mới và lý do: [tracking chung](lesson-A1-05-tracking.md) mục 8.1 đến 8.3. Narron chưa nghe duyệt.

## Review theo chuẩn mới (2026-12-26): chỉ xem, chưa sửa

Bài này viết ngày 2026-12-23, đúng luật lúc đó: tối đa ba điểm, 400–550 từ, chỉ dùng câu có in trong đặc tả. Luật mới (từ A2-03) là lesson phải dạy trọn điểm ngữ pháp. "Chưa đạt" dưới đây là so với luật mới.

Cách làm: Sonnet 5.6 (medium) đọc kịch bản, đặc tả và hình; sau đó đối chiếu lại với hình cắt đúng giây và mốc giờ đo từ bảng. "Câu N" là số dòng trong `lesson.md`, không tính dòng nghỉ. Tổng hợp cả 19 bài: [lesson-review-2026-12-26.md](../lesson-review-2026-12-26.md).

**Kết quả: chưa đạt chuẩn mới.** Bản đồ 16 mục: 9 đủ, 2 lướt, 5 thiếu.

Xem xong, người học nói được "taller / smaller than", "the tallest in the class", "very tall". Chưa nói được câu phủ định, chưa hỏi được "ai cao nhất", chưa so với chính mình (than me), và sẽ viết sai "biger".

Phần tự làm: 3/3 câu hỏi có đáp án là câu người học vừa nghe nguyên văn.

### Bản đồ

Cột Nguồn: "spec" là `spec.md` của bài, số trong [ ] là số nguồn trong spec. "Bảng nguồn" là [bản trích từ ba danh sách trình độ](../lesson-review-2026-12-26-nguon.md): [C] Core Inventory, [K] A2 Key Handbook, [Y] Young Learners Handbook.

| Nhóm | Mục | Nguồn | Đã dạy? | Câu nào, nói gì |
| --- | --- | --- | --- | --- |
| dạng | A is + -er + than + B | bảng nguồn [C] A1 149; spec «Paradigm» | đủ | 4 «Anna is taller than Tom»; 7; 8 |
| dạng | Phủ định: isn't taller than, isn't very tall | bảng nguồn [C] A1 «Scottish mountains are not very high»; spec «very» | thiếu | Chữ «not» chỉ dùng để nói về ngữ pháp (3, 11, 18, 19, 27) |
| dạng | Hỏi Is …? và trả lời Yes, he is / No, he isn't | spec «Câu tập này dùng» | lướt | 9 «Is Tom taller than Anna? No, he isn't.» Không có «Yes» |
| dạng | Hỏi so sánh nhất: Who is the tallest …? | spec «Chức năng» (chọn thứ nhất nhóm); podcast có câu «who is the tallest in the class?». Spec không có câu mẫu hỏi | thiếu | Không có |
| cách tạo | Từ ngắn: thêm -er; the + -est | spec [1] | đủ | 5 «We add e r, and we get taller»; 7; 12 «add e s t, and put the before it»; 13 |
| cách tạo | good, better, the best | spec [1] | đủ | 14, 15 |
| cách tạo | Chính tả: big → bigger, nice → nicer, happy → happier | spec [1] «Quy tắc chính tả»; bảng nguồn [Y] A1 «Your house is bigger than mine»; trang British Council A1-A2 «comparative adjectives» | thiếu | Không có. Spec cố ý bỏ, vì ba từ của tập không cần |
| dùng khi | -er than: so hai người, hai vật | spec [1] | đủ | 3, 4, 8 «You can compare things too» |
| dùng khi | the -est: một so với cả nhóm | spec [1] | đủ | 10, 11 «We are comparing her with everybody» |
| dùng khi | very: làm tính từ mạnh hơn | bảng nguồn [C] A1 161 | đủ | 16, 17 «it makes the word stronger» |
| dấu hiệu | than | spec [1] | đủ | 6 «Then we say than» |
| dấu hiệu | Cụm chỉ nhóm sau -est: in the class, in my family | bảng nguồn [C] A1 «the oldest in the class» | lướt | Chỉ có «in the class» (10, 13, 15), không giải thích, không có nhóm khác |
| không dùng khi | very không so sánh, muốn so thì dùng -er than | spec «Chỗ nhìn giống nhau» | đủ | 19 «Very does not compare. To compare two, we say, smaller than.» |
| lỗi hay gặp | gooder, goodest | spec «Chỗ nhìn giống nhau» | đủ | 14 «We don't say, gooder or goodest» |
| lỗi hay gặp | Không chồng thêm từ: more taller, very taller | trang British Council A1-A2 (từ một âm tiết thêm -er); spec «very» (tập không ghép very với -er) | thiếu | Không có |
| dùng khi | Nói về mình sau than: than me | spec [1] «She is two years older than me»; bảng nguồn [C] A2 «older than me» | thiếu | Không có; sau than chỉ có tên người, «your room», «Ronaldo» |

Không tính vào bản đồ: more / most + tính từ dài, so sánh với than và the ở mức sâu hơn (A2-08); so sánh nhất với the ở mức sâu hơn (A2-09).

**Đóng vai người học**, năm câu về ngày của mình:
- Có: «My room is smaller than your room.» (chép y câu 8)
- Không: «My bag isn't bigger than your bag.» → phải đoán cả «isn't» lẫn «bigger».
- Hỏi: «Is your house biger than my house?» → sai chính tả vì chỉ biết «add e r».
- Trả lời ngắn: «Yes, it is.» → đoán, bài chỉ có «No, he isn't».
- Về he/she: «She is the tallest in my family.» → đoán «in my family». Nếu muốn nói «cô ấy cao hơn tôi» thì không biết dùng «me» hay «I».

### Câu nên sửa

| Câu | Nguyên văn | Vấn đề | Nên nói |
| --- | --- | --- | --- |
| 5, 12 | «Tall is a short word.» / «With a short word like tall or small» | «short» vừa nghĩa là từ ngắn, vừa là «thấp», trái nghĩa với tall. Người A1 dễ rối | «With words like tall, old, and small, add E R.» |
| 9 | «To ask, put is first.» | Nghe bằng tai, «put is first» khó tách nghĩa | «To ask a question, start with is.» |
| 15 | «Better compares two sides. He is a better player than Ronaldo.» | «He» là ai không ai biết. «two sides» khó hiểu | «Better compares two. Anna is a better player than Tom.» |
| 15 | «Anna is the best in the class.» | Giỏi nhất về cái gì? Đứng một mình thì cụt | «Anna is the best player in the class.» |
| 16 | «He is a very good friend.» | «He» không có người đứng trước (câu 15 vừa nói Ronaldo, Anna) | Câu chung với podcast, giữ nguyên. Thêm một câu trước nó: «Tom helps me every day. He is a very good friend.» |
| 17 | «Very goes before the word» | Rộng quá: không đi trước từ nào cũng được | «Very goes before a word like tall, small, or good.» |
| 18 | «I am not talking about your room.» | Gượng, ý «không so sánh» không rõ | «I don't compare it with your room.» |
| 19 | «To compare two, we say, smaller than.» | Nghe như so hai thứ thì luôn dùng «smaller than» | «To compare two, use e r and than. My room is smaller than your room.» |

### Ví dụ và phần tự làm

- 10 câu ví dụ khác nhau (không tính câu lặp, câu trả lời ngắn, cụm «very tall / small / good»). Chỉ 3 tính từ: tall, small, good. Động từ chỉ có be.
- Khoảng 4 tình huống: chiều cao trong lớp (chiếm phần lớn), hai căn phòng, người chơi giỏi, người bạn tốt. Không có tuổi, giá, gia đình, nhà, đường đi.
- Lấy từ podcast: câu 4, 10, 13, 16 (cùng nhân vật Anna, Tom ở 7, 9, 15).
- Ba câu «Your turn» lặp nguyên văn câu đã nghe (21-22 = câu 4; 23-24 = câu 13; 25-26 = câu 15). Người xem chỉ cần nhớ, không phải tự tạo. Không câu nào thử than, very, câu hỏi hay câu phủ định.

### Hình trên bảng

8 trong 23 dòng chữ từ ba từ trở lên đứng chưa tới 1 giây trước khi bị lau.

| Lúc | Vấn đề | Nên |
| --- | --- | --- |
| 0:26–0:30 | "Tall", "e r", "taller." ba hàng rời; "taller." đứng 0,1 giây | Một dòng tall → taller, giữ hết điểm một |
| 0:31–0:36 | Hình than nối Anna với Tom tốt, nhưng câu đầy đủ đã bị lau | Giữ câu, khoanh than ngay trong câu |
| 1:05–1:25 | tall, small, good lên từng cái rồi bị lau | Bảng ba cột: tall / taller / the tallest; good / better / the best; nhắc lại ở tổng kết |
| 1:27–1:31 | Hai người giống hệt nhau cho "a better player than Ronaldo" | Thêm quả bóng, hoặc đổi câu |
| 1:47–1:51 | "My room is very small." đi với một ô vuông khó nhận ra là phòng | Phòng có cái giường chiếm hết chỗ |
| 2:46–2:49 | Dòng tổng kết thứ ba chỉ có "Very" | very tall |

### Nên thêm hoặc đổi

1. **Câu phủ định và câu «Yes».** Không có thì người học không cãi lại hay trả lời được.
   - «To say no, add not. Tom isn't taller than Anna. My room isn't very big.»
   - «Is Anna taller than Tom? Yes, she is.»
2. **Chính tả khi thêm -er, -est.** Theo đúng câu 5, người học sẽ viết «biger», «niceer».
   - «Big, bigger, the biggest. Write G two times. Nice, nicer, the nicest. Just add R and S T.»
   - «Happy, happier, the happiest. The Y changes to I.»
3. **So với chính mình: than me.** Đây là câu người học cần nhất trong đời thật.
   - «My brother is taller than me.» «You're older than me.»
4. **Hỏi ai nhất.**
   - «To ask about a group, say, who. Who is the tallest in your family? My dad is.»
5. **Lỗi chồng từ.**
   - «Don't say, more taller, or very taller. Just say, taller.»
6. **Thêm ví dụ đời thường với từ A1 khác** (old, big, nice), và nhóm khác ngoài lớp: «I am the oldest in my family.» «This bag is bigger than that bag.»
7. **Thay ba câu «Your turn»** bằng câu mới, phải tự tạo: «My house is, blank, than your house. The word is big.» «Say no: Tom is taller than Anna.» «Very small, or smaller? My room is, blank, than your room.»
8. **Bảng ba cột** như phần "Hình trên bảng", và sửa các câu 9, 15, 16, 18.
9. **Một câu chặn cho từ dài:** «Long words, like beautiful, are different. We learn them in another lesson.» Không có câu này, người học sẽ nói «beautifuller».

### Cần chốt

- Thêm big, nice, happy, old, than me, who là vượt ba từ spec đang khoá, nên sửa spec trước.
- "small" cho người không sai, nhưng trái nghĩa tự nhiên của taller là shorter. Bạn chọn có đổi không.

## Làm lại theo chuẩn mới (2026-12-26)

Viết lại lesson từ đầu theo bản đồ 18 mục mới thêm vào `spec.md`. Podcast không đổi chữ nào.

### Bản đồ và lượt dạy

| Mục | Lượt | Mục | Lượt |
| --- | --- | --- | --- |
| D1 so sánh hơn | 4, 5, 8, 9 | C4 happy | 25, 26 |
| D2 so sánh nhất | 15, 16, 17 | C5 good | 27 |
| D3 phủ định | 10, 32, 38 | U1 lúc dùng | 28, 29 |
| D4 hỏi Is, trả lời ngắn | 11, 12, 39 | U2 very | 30, 31, 32 |
| D5 hỏi who | 13, 18 | S1 than, than me | 5, 6 |
| C1 thêm -er, -est | 19, 20 | S2 in my family, in the class | 15, 16, 17 |
| C2 nice | 21, 22 | N1 very không so sánh | 33, 34 |
| C3 big, hot | 23, 24 | N2 từ dài | 35 |
| | | L1, L2 lỗi | 36, 37 |

### «Nên thêm hoặc đổi»

| Mục | Đã làm |
| --- | --- |
| 1 Phủ định và «Yes» | Lượt 10, 12, 32, 38, 39 |
| 2 Chính tả | Lượt 19 đến 26 |
| 3 Than me | Lượt 6 |
| 4 Hỏi ai nhất | Lượt 18, câu hỏi 4 |
| 5 Lỗi chồng từ | Lượt 36 |
| 6 Ví dụ đời thường, old, big, nice | Gia đình, túi, điện thoại, công viên, thời tiết, học, cà phê, hàng xóm, nhà |
| 7 «Your turn» | Năm câu mới, câu trả lời chưa nghe nguyên văn |
| 8 Bảng ba cột, sửa câu 9, 15, 16, 18 | Cột Bảng lượt 19 đến 27; các câu viết lại (11, 31, 33) |
| 9 Từ dài | Lượt 35 |

Quyết định: người thì dùng shorter, vật mới dùng smaller. Podcast vẫn nói small cho Tom. So sánh nhất ngắn (the oldest, in my family) vẫn ở tập này vì trục của A1-12 trong planning.md là «So sánh hơn và so sánh nhất» và câu chung 2 có the tallest; so sánh nhất với the ở mức sâu hơn thuộc A2-09.

802 từ, 55 lượt, 5 khoảng lặng.

Nguồn mở thêm: British Council «Comparative adjectives» A1–A2; British Council «Questions and negatives». Hai địa chỉ khác (superlative adjectives A1–A2, hai dạng question forms) trả 404.

Thiếu nguồn: xem `auto/gaps.md` của tập.

Chưa kiểm: chưa có người đọc duyệt; chưa thu, chưa dựng, chưa chạy `review-narron-episode`. Audio, mốc từ và bảng cũ thuộc lời cũ.

## Đọc lại và chỉnh tay (2026-12-26)

Đọc từng lượt như người học nghe một lần, sau khi agent viết xong. Số lượt là số trong `lesson.md`.

| Lượt | Lời bây giờ | Vì sao đổi |
|---|---|---|
| 47 | Number four. One person in your friend's family is happier than all the others. Ask which person. Start with the word who. | Câu đề cũ khó hiểu |
| 51 | So remember. For two, we say older than. For one in a group, we say the oldest. The word very makes a word stronger. | `Older than is for two` nghe dễ rối; nói số người trước |
| 53 | In our podcast, a teacher called Ada has a class photo tomorrow. She needs to tell Tom where to stand. | Giới thiệu người trong podcast trước khi hỏi về họ |

## Bảng phấn và gói đăng (2026-12-26)

- Bảng mới: 211 op, 45 tấm bảng đầy (mỗi định dạng); `check` sạch, `visuals` và `pack` đạt. Chưa thu âm, chưa dựng video.
- Khác cột Bảng: ít lau hơn; bảng chính tả ba cột đứng suốt lượt 19 đến 27, câu ví dụ thay nhau phía trên (không vẽ điện thoại, mặt trời, cà phê vì hết chỗ).
- Lượt 15 không khoanh một người; lượt 17 không viết `in the class` (lượt đó không đọc); lượt 47, 48 không viết `happy, your family`.
- Lượt 43 đầu bài là `2. Say no to this.` thay cho `No!`; lượt 51 dòng very là `very makes a word stronger`.
- Thiếu hình: hai công viên hoặc hai điện thoại khác nhau rõ, một người được khoanh trong nhóm.
- Xem lại ảnh bảng (2026-12-26): viết `neighbour` theo kiểu Anh; nhãn dòng 3 là `two` và `a group`; `My grandma is the oldest / in my family.` ngắt đúng nghĩa.
