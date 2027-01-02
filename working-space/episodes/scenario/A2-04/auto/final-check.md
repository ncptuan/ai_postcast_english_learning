<!-- narron-check: podcast=pass lesson=pass link=pass changes=2 -->

# A2-04 — Kiểm cuối sau khi sửa theo đánh giá thính giả

| Bên | Kết luận |
| --- | --- |
| Podcast | **Đạt**, không cần sửa |
| Lesson | **Đạt**, có 2 chỗ nên sửa |
| Liên kết | **Đạt** |

Hai chỗ nên sửa đều ở lesson và không chặn việc thu. Cả hai bên chưa có audio, nên sửa lúc này không phải thu lại gì.

# Podcast

## 1. Đời sống trong chuyện

Chuyện đứng được: dễ theo, liền mạch, có thể xảy ra. Người nghe A2 kể lại được sau một lần: trưa thứ Bảy ở bàn bếp nhà Omar, chiếc nhẫn cầu hôn mất, Omar nghi em trai, gọi em hỏi lúc đó mình đang làm gì, và nhẫn nằm trong túi tạp dề đang giặt. `he` và `she` chỉ đúng người. Cuộc gọi được đặt chỗ bằng giờ nghỉ trưa của Hadi. Không thấy nhịp nào bẻ chuyện chỉ để nói câu bài.

Kết được nhìn thấy: Narron thấy chiếc nhẫn, Hadi cười trong điện thoại và xin đến chụp ảnh.

Hai chỗ kiểm cuối lần trước yêu cầu đã vào kịch bản: `Does Mom know?` và `He was happy that I asked him.`

## 2. Bám bài và hợp đồng

- **Độ dài:** 2.088 từ, khoảng 13,1 phút ở 160 từ/phút. Nằm trong khung thường 12–15 phút.
- **`[clear]`:** 4 lần, đúng chỗ.
- **Lát bài:** đủ D4, U2, S2, ba lần dừng, mỗi lần gọi tên mẫu trên câu vừa nói, rồi quay lại đúng chỗ chuyện.
- **Từ mới:** worried và excited được gloss trong nhịp, đúng nghĩa đã khoá.
- **Cuối tập:** chào khép chuyện, lời mời, ba câu shadow, câu về việc của người nghe, đủ bốn ý lời kết.
- **Ghi chú, không tính là chỗ sửa:** trước lần dừng một, mẫu «việc đang làm thì có việc xen vào» chỉ được Omar nói trọn một lần (dòng 14). Dòng 10 và 12 dẫn tới tiếng chuông. Tôi coi là đủ.

## 3. Hai người ngồi nói

Nghe như hai người thật: câu ngắn, Narron đáp đúng điều vừa nghe, chuyện cái ô và nồi súp dở có tiếng cười. Lần dừng ba rơi vào lúc đang chờ cửa máy giặt, bài đứng trước chuyện một chút nhưng ngắn, và câu quay lại «Two minutes» nối được.

# Lesson

**Đạt.**

## Kiểm

1. `pair_status.py A2-04` không báo lỗi nào.
2. **Trọn bài:** đủ. Sáu câu hỏi đều có lượt trả lời:
   - Trông thế nào: lượt 4, `I was studying. We were watching television.`
   - Tạo thế nào: lượt 5, `Use was or were, and then the verb with I N G.`, và lượt 12–15.
   - Dùng khi nào: lượt 16–22.
   - Từ đi kèm: lượt 23–26.
   - Khi nào không dùng, nói gì thay: lượt 27–28.
   - Hay sai chỗ nào: lượt 29–32.
   - Câu thử ngoài kịch bản: `I was walking home when it started to rain.` Bài cho đủ để dựng câu này.
   - Chỗ hở của **file bài** (không phải của lesson): N1 chỉ nêu `need`. Muốn thêm từ trạng thái khác thì cần nguồn trong `spec.md`.
3. Dạng và quy tắc đều có trong file bài. Chỗ sửa lần trước ở lượt 7 (`a yes or no question`) đã vào kịch bản.
4. Còn hai chỗ dễ hiểu sai, ở lượt 11 và lượt 29–30 (dưới đây).
5. Cột Bảng một mình vẫn ra ý chính.
6. Hình khớp lời theo mô tả trong bảng. Chưa có ảnh render để xem.
7. Không thấy chữ bảng nào ngoài lời Narron, số thứ tự, đầu cột và thẻ podcast.
8. Năm câu «Your turn» làm được từ video và hỏi năm phần khác nhau.
9. Việc giao nghe chỉ hỏi điều podcast nói ra, không lộ kết.
10. Không chọi với podcast.

## Chỗ sửa (lesson)

Sửa cùng hàng trong `lesson.md` và `script/A2-04-lesson.txt`, rồi chạy lại `pair_status.py`.

**1. Lượt 11.** `to ask what happened ... use did` dễ làm người học nói `What did happen?`. Chính lượt 1 của bài nói `what happened?`, không có did, và bảng đang viết `what happened: did`. Quy tắc trong file bài (D5) là câu hỏi có chủ ngữ.

→ `Narron: [clear] But to ask when or how a finished thing happened, use did, and the first form of the verb. When did it happen? How did they travel?`

Bảng: thay `what happened: did` bằng `finished: did`.

**2. Lượt 29–30.** `Jane cooked dinner. She started after they arrived.` Một mình câu `Jane cooked dinner` không nói là sau khi khách tới. Nghĩa đó chỉ có khi đi với `When the guests arrived`, đúng như cặp câu trong `spec.md`.

→ Lượt 29: `Narron: [clear] Part six. Three mistakes. One. The two forms don't mean the same. When the guests arrived, Jane was cooking dinner. She started before they arrived.`

→ Lượt 30: `Narron: [steady] When the guests arrived, Jane cooked dinner. She started after they arrived.`

Bảng lượt 29: `When the guests arrived,`, `Jane was cooking dinner.`, `before they arrived`. Lượt 30: thêm `When the guests arrived,` trước `Jane cooked dinner.`

# Liên kết

**Đạt.**

- Ba câu chung (`What were you doing?`, `I was studying.`, `I was very worried.`) có trong cả hai kịch bản.
- Đáp án việc nghe (`a very big umbrella`) có trong podcast, không có trong lesson.
- `when`, `while`, `was` và `were` được dạy không chọi nhau giữa hai bên.
- Hai chỗ sửa ở trên không đụng câu chung hay câu đáp án.

# Ghi thêm

- Trong `working-space/tools/voice` chưa thấy giọng `Omar`, như `auto/decisions.md` đã nêu. Cần thêm trước khi thu podcast.
- Bước này chỉ ghi file này. Phần `Review` trong file theo dõi lesson không được thêm.
