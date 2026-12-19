# Review NS-06 (góc nhìn thính giả nghe một lần)

Không đọc spec, bài học, scenario, guest sheet hay `rules/`. Chỉ nghe `working_space/dialogue/episodes/NS-06.txt`. Chưa có review cũ của NS-06 trong thư mục này.

## Tóm tắt điều nghe được

Sáng thứ Bảy, trong phòng học nhỏ ở thư viện, Ren tập cho bài test thứ Hai: máy hỏi một câu, 45 giây, không chuẩn bị. Ren chờ 12–20 giây rồi mới nói. Anh đọc một báo cáo nghiên cứu ở Nhật, mừng vì tưởng câu dài sẽ ra nhanh. Anh đọc bảng số lúc nửa đêm và thấy bảng không nói câu dài hơn. Anh đổi kế hoạch: nói ngay từ giây đầu, câu ngắn, câu nối câu. Cuối tập anh tập lại.
Phần tóm tắt này khớp với lời thoại. Chỗ lệch duy nhất là phần "tập lại" (xem lỗi 2).

## Hành động của tập

**Hành động:** Ren phải bắt đầu nói ngay ở giây đầu thay vì chờ một câu lớn, và anh chọn cách đó sau khi đọc đúng báo cáo (cái nó nói, cái bảng số không nói).

**Câu đầu tiên nói cái gì sai, và mọi câu nhắc lại:**
- L11–L12: "…I want a new job because" / "I counted twelve seconds before your first word."
- L14: "I check every word before I say it… I build it first, and then I'm afraid of it."
- L16: "I waited twenty seconds for one big, good sentence."
- L18: "I just don't want to wait again."
- L37: "On Monday I start with one big sentence, and I don't wait."
- L75: "The long sentences don't come by Monday."
- L93: "I start at the first second. One short sentence."
- L104: "Last Saturday the beep caught me waiting. Today it caught me talking."

Đây là một bức tranh: Ren, trước màn hình, đứng im để dựng một câu lớn. L37 là kế hoạch sai (cho rằng shadowing làm câu dài ra nhanh), L75 và L93 sửa kế hoạch đó. Vẫn cùng một cái sai là "chờ", nên không vỡ.

**Ba câu trả lời từ lời thoại:**
1. *Ai phải làm?* Ren. Bài test là của anh, thứ Hai lúc chín giờ, không ai nói thay được (L4, L18).
2. *Ai nhờ, hay vì sao là việc của anh?* Không ai nhờ. Việc này là của Ren vì anh cần công việc (L7), và anh từ chối nhờ khách sạn thêm giờ (L17–L18). Lý do được nói rõ.
3. *Lý do còn đứng khi đếm ai sở hữu, ai làm được, ở đâu?* Còn. Bài test là của Ren. Không ai làm hộ được. Anh tập ở thư viện, nơi nói to được. Narron đề nghị giúp và bị từ chối bằng một lý do người ta có thể nói thật (L18).

**Câu chuyện có ý nghĩa không:** Có. Một người sợ chờ, đọc nhầm một bản tóm tắt, rồi đọc lại bảng số, đổi cách nói. Mỗi bước dẫn tới bước sau.

**Sự kiện có xảy ra theo thứ tự đó không:** Có. Thứ Năm tối tìm báo cáo và đọc tóm tắt (L24, L37), nửa đêm đọc bảng (L47), thứ Sáu đếm 45 giây ở lò bánh (L20), thứ Bảy tập ở thư viện. Mỗi lần nhắc ngày đều đứng đúng chỗ.

**Tuyến đường (nơi chốn):** Chỉ một chỗ hiện tại là phòng học thư viện. Các chỗ khác chỉ là kể lại, mỗi chỗ có đúng một việc: nhà, laptop (tập hỏng, L16); giường, điện thoại (tìm báo cáo, L24); lò bánh (đếm 45 giây, L20). Không ai di chuyển. Đồng hồ và điện thoại nằm trên bàn (L4), điện thoại sáng lên ngay đó (L76). **Không có lỗi tuyến đường.**

## Các lỗi, nặng nhất trước

Danh sách đầy đủ: 11 lỗi. Lỗi 1–2 làm vỡ truyện. Lỗi 3–5 làm hỏng cái bài học nói. Lỗi 6–11 chỉ làm câu cứng.

### 1. [Vỡ] L61 dính hai lượt thoại vào một dòng

Dòng gốc: `Ren: [steady] That one is different. It says the sentences did not get more complex, but they got longer.Narron: [curious] So which page do you believe?`

Khi render, "Narron:" sẽ bị đọc to bằng giọng Ren, và câu hỏi "So which page do you believe?" mất lượt riêng. Thay bằng ba lượt tách dòng:

```
Ren: [steady] That one is different. It says the sentences did not get more complex, but they got longer.
Narron: [curious] So which page do you believe?
Ren: [unsure] On Thursday night, I didn't know. Should I keep my plan for Monday?
```

### 2. [Vỡ] L99–L104: lần tập lại dùng đúng câu hỏi cũ, nên "bằng chứng" thành điều tập vừa dạy là không đáng tin

L89 vừa nói: không biết bao nhiêu cải thiện đến từ "lần thứ hai với cùng các câu hỏi". Rồi L99 bắt Ren trả lời lại đúng "Tell us about your last job", câu anh vừa tập hai lần, và L103–L104 coi kết quả là chứng cứ kế hoạch chạy. Người nghe tinh ý sẽ thấy tập chính mình làm điều nó vừa cảnh báo. Câu "You were quiet one time" (L103) cũng không có chỗ nào để nghe thấy, vì lượt L100 không có khoảng lặng nào được đánh dấu.

Thay L99–L103 bằng câu hỏi mới, giống thứ Hai:

```
Narron: [warmly] Do you want to try it again, and record it? I'm the screen again. New question, like Monday. Question two. What do you do on a day off? Go.
Ren: [steady] On my day off I walk my daughter to school. Then I make lunch. We go to the park. She runs, and I watch. I like Sunday, because
Narron: [warmly] That's the timer.
Ren: [smiling] It rang on because again.
Narron: [smiling] Same word. New question. That's four sentences, and you started a fifth. You didn't wait.
```

L104 ("Last Saturday the beep caught me waiting. Today it caught me talking.") giữ nguyên. Số câu ở L103 phải khớp lượt Ren (ở trên: bốn câu, câu thứ năm bắt đầu).

### 3. [Bài học] L79: Ren viết cho Mika "my sentences get longer"

Bản báo cáo nói về sinh viên, không nói về câu của Ren. Dòng thay: `I write, the summary says sentences get longer. The table does not show that. But fluency went up, in the same 45 seconds.` Đây cũng là câu Ren sẽ nói lại ở L116, nên phải đúng.

### 4. [Bài học] L95: Narron lấy kết quả của báo cáo áp vào thứ Hai

"Saying more didn't make each sentence worse" nói về sinh viên sau 12 tuần. Nó không nói gì về Ren nói ngay giây đầu. Điều này đi ngược với chính bài học "nói điều mình biết, điều chưa biết". Thay L95–L96:

```
Narron: [steady] The report didn't test Monday. In it, the students said more, and the mistakes in each sentence stayed about the same. So maybe talking first costs you little. You'll see on Monday.
Ren: [steady] So I make mistakes, and I keep going. I don't know what the hotel wants. But a short sentence that ends is better than a big one that doesn't.
```

Thay luôn câu "Nobody there says every sentence is perfect" (Ren không biết khách sạn nghĩ gì), nên L96 mới ở trên cũng sửa lỗi 9.

### 5. [Bài học] L35–L36: "accuracy" nghe một lần rồi biến mất, sau đó thành "mistakes"

L35 nói "accuracy remained the same", L36 chỉ giải thích "improved" và "significantly". Từ L42 trở đi Narron nói "mistakes". Người nghe không biết "accuracy" và "mistakes" là một. Thêm vào L36: `Accuracy means how few mistakes.` Giữ nguyên "mistakes" ở các lượt sau.

### 6. [Cứng] L64: "the two fluency things" không tự đứng được

Cái được nhắc là hai số của fluency ở L47, cách 17 lượt. Dòng thay: `For sounds in one second, and for time really talking, the number is under point oh five.`

### 7. [Cứng] L12: "before your first word" mâu thuẫn với lượt L11 mở bằng "Um. One moment."

Người nghe nghe "Um" như lời đầu tiên. Dòng thay: `That's the timer. I counted twelve seconds of nothing before you said "um."`

### 8. [Cứng/Bài học] L112–L120: phần nhắc lại chỉ lặp câu của báo cáo, không có câu người nghe dùng lại được

L113–L115 là câu riêng của báo cáo này ("both groups said more"). Cái người nghe mang về được là câu nói mức độ chắc chắn ("It may help. I don't know how much." ở L98; "I say maybe." ở L90), và nó không có mặt trong lượt đọc chung. L115 "No group did nothing" cũng là một câu người ta không nói. L120 "good English" không nói câu tiếng Anh nào. Thêm một lượt hỏi trước L112, và đổi L115, L120:

```
Narron: [curious] Mika writes again tonight. Does shadowing work? What do you write?
Ren: [steady] Both groups got better in the same 45 seconds. It may help. I don't know how much.
...
Narron: [steady] Both groups practiced. There was no group that did nothing.
...
Narron: [steady] Saying what you know, and saying "it may help, I don't know how much," is good English.
```

Lượt đọc chung L116 thêm câu "It may help. I don't know how much."

### 9. [Cứng] L96: "Nobody there says every sentence is perfect"

Ren không biết khách sạn nghĩ gì. Đã thay cùng lỗi 4.

### 10. [Cứng] L28: nhóm kia "waited a little"

Chữ "wait" là hành động sai của cả tập (Ren chờ). Người học nghe "waited a little" như đúng hành động đó. Đổi thành: `The other group heard the whole sentence, stopped for a second, and said it back.` Giữ nghĩa, đổi động từ.

### 11. [Cứng, nhỏ] L3: "It has a door."

Chi tiết không có việc gì về sau. Hoặc cắt, hoặc để cạnh "so he can talk out loud" nếu cần giải thích vì sao phòng quan trọng.

## Những dòng đang chạy tốt (chỉ nêu dòng sau này có thể bị cắt nhầm)

- **L55 "Saying more is not saying longer sentences."** Giữ. Nó chặn đúng chỗ người nghe vừa nghe "said more" và sẽ hiểu thành "nói dài hơn".
- **L70–L73 (đếm "I worked in a bakery for six years", tám từ).** Giữ. Đây là chỗ con số trong báo cáo (bảy hoặc tám từ) thành thứ người nghe chạm được, và nó trả lời "Was it clear?".
- **L39–L45 (các bình luận).** Giữ. Ba người, ba loại phát biểu, và Narron hỏi "Did that person show a test?" là cách phân biệt thật.
- **L82–L86 (không có nhóm không tập, cùng năm câu hỏi).** Giữ. Đây là nền cho L89–L91.
- **L18 (từ chối nhờ khách sạn).** Giữ. Nó là lý do việc này thuộc về Ren.

## Điểm

| Hạng mục | Điểm |
|---|---|
| Ý nghĩa (meaning) | 8 |
| Logic | 6.5 |
| Nói tự nhiên (natural talk) | 7.5 |
| Bài học chạm tới tai | 6.5 |
| Nhịp (rhythm) | 7.5 |
| **Tổng** | **7** |

Tổng không phải trung bình. Hành động rõ, ba câu trả lời đứng vững, tuyến đường một đường, và tập có điểm thật: người nghe sẽ nhớ "bảng số không nói câu dài hơn". Điểm dừng ở 7 vì lần tập lại cuối (lỗi 2) bỏ chính điều tập vừa dạy, và câu người nghe được yêu cầu nhắc lại (lỗi 8) chưa phải câu họ dùng được. Sửa lỗi 1–2 rồi 3–5 đưa tổng lên 8. Lỗi 6–11 làm câu mượt hơn, không đổi điểm.
