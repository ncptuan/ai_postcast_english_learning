# Plan thực hiện: lesson đi cùng podcast

Lập ngày 2026-12-23. File này trả lời **làm gì, theo thứ tự nào, tới đâu rồi**. Lý do và thiết kế chi tiết nằm ở [lesson-di-cung-podcast.md](lesson-di-cung-podcast.md); các số mục nhắc tới bên dưới là mục trong file đó.

## Đích đến

Gọi flow với một ID, flow tự xem podcast và lesson bên nào còn thiếu rồi làm bên đó. Mỗi ID đủ bộ có 4 video: podcast dọc, podcast ngang, lesson dọc, lesson ngang.

## Cách làm việc

- Làm lần lượt từng bước. Cuối mỗi bước có một **điểm duyệt**: Narron xem và đồng ý thì mới sang bước sau.
- Làm A1-05 bằng tay trước (bước 1–5), rồi mới sửa skill (bước 6–7).
- Xong việc nào thì đánh dấu `[x]` việc đó và cập nhật bảng dưới.
- Podcast đã có thì chỉ đọc, không sửa.
- Viết kịch bản thì đối chiếu từng mục với đặc tả gốc để tìm chỗ thiếu.
- Mỗi ID có một file tracking trong `docs/`, ghi lại từng bước đã làm: [A1-05](lesson-A1-05-tracking.md).
- Mỗi lần review cũng ghi vào file tracking: đã kiểm gì, kết quả, đã sửa gì, và bài học cho workflow. Bước 6 và 7 viết skill từ phần bài học này.

## Tiến độ

| Bước | Việc | Trạng thái |
|---|---|---|
| 0 | Chốt thiết kế | Xong |
| 1 | Kịch bản lesson A1-05 | Xong |
| 2 | Audio A1-05 | Xong |
| 3 | Bảng phấn và đoạn thử 20 giây | Xong |
| 4 | Video lesson A1-05 hoàn chỉnh | Xong |
| 5 | Thumbnail, mô tả và đăng A1-05 | **Đã duyệt, chờ Narron đăng** |
| 6 | Quy tắc lesson và script kiểm tra | Xong |
| 7 | Sửa bốn skill | Xong |
| 8 | Chạy thử flow trên ba ID khác | **Tiếp theo** |
| 9 | Làm bù các ID cũ | Chưa làm |

## Bước 1. Kịch bản lesson A1-05

- [x] Viết file cặp `working_space/lesson/beginning_to_c2/A1-05/pair.md` theo mục 4. Podcast A1-05 đã thu, nên lấy câu chung từ podcast.
- [x] Viết `lesson.md` cùng thư mục, từ bản nháp ở mục 10. Mỗi câu ghi rõ bảng làm gì: viết, vẽ, lau hoặc để trống.
- [x] Viết `working_space/dialogue/episodes/A1-05-lesson.txt`, chỉ gồm lời đọc.
- [x] Tự kiểm tra theo mục 6: đúng đặc tả, 400–550 từ, câu chung có trong cả hai kịch bản, không lộ đáp án việc giao nghe.

**Narron duyệt:** lời giảng có dễ hiểu và đúng ý không.

## Bước 2. Audio A1-05

- [x] Thêm cách ghi khoảng lặng vào kịch bản, và cho `render_dialogue.py` chèn đúng chỗ, với cả Voicebox và ElevenLabs. Kịch bản podcast cũ phải chạy như trước.
- [x] Thu một đoạn ngắn bằng Voicebox, nghe cạnh podcast A1-05 để so giọng Narron. Giống thì dùng Voicebox (không tốn phí), lệch thì dùng ElevenLabs.
- [x] Thu cả bài ra `dialogue/out/A1-05-lesson.mp3`. Tổng thời lượng 3–5 phút.
- [x] Lấy thời điểm từng từ từ audio.

**Narron duyệt:** tốc độ đọc, và khoảng lặng có đủ để trả lời không.

## Bước 3. Bảng phấn và đoạn thử 20 giây

- [x] Ghim phiên bản lemo-opuscar trong repo này, commit `439b98a`.
- [x] Chép động cơ vẽ Chalkboard vào repo, kèm giấy phép và font EMS Delight. Bỏ chữ Hán, ô kẻ và bảng trượt.
- [x] Làm trang vẽ dùng chung, đọc nội dung từ file dữ liệu của từng ID.
- [x] Làm bốn thao tác: viết theo từng từ, vẽ hình, lau, để trống.
- [x] Làm bộ hình cho A1-05: hộp, mặt bàn, dấu ghim, phố, xe buýt, người (đứng, ngồi), khung thành phố, sách, ghế, cửa hàng, trường, tờ giấy, mũi tên.
- [x] Làm hai bố cục, dọc trước rồi ngang. Không có Narron trên bảng.
- [ ] Xuất 6–8 ảnh tĩnh mỗi khung và xem bản dọc trên điện thoại.
- [x] Xuất đoạn 20 giây bản dọc, có một câu ví dụ và một lần viết sai rồi lau.

**Narron duyệt:** chữ chạy khớp lời, không trễ, không lộ trước, và đọc rõ trên điện thoại. Đây là điểm duyệt quan trọng nhất. Chưa đạt thì sửa ở đây, không đi tiếp.

## Bước 4. Video lesson A1-05 hoàn chỉnh

- [x] Render từng đoạn cho cả hai khung, rồi ghép.
- [x] Thêm tiếng phấn nhỏ dưới giọng.
- [x] Ẩn phụ đề ở những câu bảng đang viết. Phụ đề bản dọc kết thúc ở y = 1480.
- [x] Xuất phụ đề `.srt` tiếng Anh.
- [x] Kiểm tra: thời lượng khớp audio, nét cuối vẽ xong, hai bản cùng nội dung.
- [x] Ghi lại thời gian render, để ước tính cho các ID sau.

Kết quả: `animation/A1-05-lesson/A1-05-lesson.vertical.mp4` và `A1-05-lesson.mp4`.

**Narron duyệt:** cả hai video. Nên nhờ thêm 2–3 người học A1 xem và thử làm ba câu hỏi.

## Bước 5. Thumbnail, mô tả và đăng A1-05

- [x] Làm thumbnail dọc và ngang. Nhìn là phân biệt được Lesson với Podcast.
- [x] Viết tiêu đề và mô tả YouTube, caption TikTok, bài Facebook.
- [ ] Đăng ở chế độ riêng tư, lưu link vào `link.md`, điền link qua lại giữa hai video, rồi công khai. Podcast A1-05 cũng chưa có `link.md`.

**Narron làm:** đăng video và gửi lại link.

## Bước 6. Quy tắc lesson và script kiểm tra

- [x] Viết `_bmad-output/specs/spec-lesson-video/SPEC.md` từ những gì đã đạt ở A1-05, gồm cả khung riêng cho khoá NS.
- [x] Viết `pair_status.py {ID}` theo mục 3.3 đến 3.5, kèm test.
- [x] Sửa câu kết trong SPEC podcast thành "today's episode". Chỉ áp dụng cho tập mới.
- [x] Cập nhật `AGENTS.md` với đường dẫn và lệnh mới, gồm dòng `[pause 3]` trong file lời đọc.

**Xong khi:** script báo đúng trạng thái của 19 ID đang có podcast.

## Bước 7. Sửa bốn skill

Sửa trong `skills/`, rồi chép sang `.claude/skills/` và `.agents/skills/`. Giữ nguyên tên skill. Quy tắc lesson nằm ở `references/lesson.md` của từng skill.

- [x] `narron-episode`: lập file cặp, viết cả hai kịch bản, đối chiếu từng mục với đặc tả và ghi file tracking.
- [x] `review-narron-episode`: chấm cả hai trong một lượt, ra kết luận riêng từng bên và phần liên kết.
- [x] `narron-video`: podcast dùng renderer cũ, lesson dùng bảng phấn.
- [x] `narron-thumbnail`: làm cả hai bộ. Podcast mới mở tiêu đề bằng câu chuyện.

**Xong khi:** thử đủ bốn trường hợp ở mục 3.2, và bên đã có không bị đổi file nào.

Đã thử bốn trường hợp bằng test của `pair_status.py`. Chưa có lần nào cho model chạy chính các skill; việc đó làm ở bước 8, trên Sonnet 5.6 medium.

## Bước 8. Chạy thử flow trên ba ID

- [ ] Một ID mới, chưa có gì: flow làm cả podcast và lesson.
- [ ] A1-02, đã có podcast: flow chỉ làm lesson.
- [ ] NS-02, đã có podcast: flow chỉ làm lesson, theo khung làm mẫu.

**Narron duyệt:** cả ba ID, và flow chạy hết mà không phải sửa tay.

## Bước 9. Làm bù các ID cũ

- [ ] Xem số liệu các cặp đã đăng: người xem rời lesson ở giây nào, bao nhiêu người đi từ lesson sang podcast.
- [ ] Quyết định làm tiếp, đổi cách làm, hay dừng.
- [ ] Nếu tiếp, chọn thứ tự rồi làm từng nhóm nhỏ. Viết và review xong một nhóm rồi mới thu audio.

| Nhóm | Các ID còn lại sau bước 8 |
|---|---|
| A1 | A1-01, A1-03, A1-04, A1-06 đến A1-12 |
| A2 | A2-01 |
| NS | NS-01, NS-03, NS-04. NS-05 và NS-06 làm sau cùng |

A1-09 đến A1-12, A2-01 và NS-04 đến NS-06 cũng chưa có video podcast. Khi gọi khâu video cho các ID này, flow làm cả hai bên.

## Những điều chưa chắc

| Chưa biết | Trả lời ở |
|---|---|
| Giọng Narron trên Voicebox có khớp giọng trong podcast đã đăng không | Bước 2 |
| Phấn có theo kịp lời ở tốc độ đọc cho người A1 không | Bước 3 |
| Render một lesson hai khung mất bao lâu | Bước 4 |
| Khung lesson cho khoá NS có dạy được không | Bước 8 |

## Nhật ký

| Ngày | Đã làm hoặc đã đổi |
|---|---|
| 2026-12-23 | Chốt thiết kế: flow hai lượt, Chalkboard, viết theo lời, hai khung với khung dọc là chính, không có Narron trên bảng, giữ tên skill |
| 2026-12-23 | Viết xong bước 1: `pair.md`, `lesson.md`, `A1-05-lesson.txt` (28 lượt, 419 từ). Câu chung có trong cả hai kịch bản, đáp án không nằm trong lesson. Bổ sung danh sách hình ở bước 3. Chờ duyệt |
| 2026-12-23 | Đối chiếu lesson A1-05 với đặc tả, sửa 3 chỗ thiếu (nay 29 lượt, 449 từ). Thêm file tracking. Vẫn chờ duyệt |
| 2026-12-23 | Narron duyệt bước 1 sau khi sửa lượt 2, 18, 28 và việc giao nghe (29 lượt, 454 từ). Tiếp theo là bước 2 |
| 2026-12-23 | Bước 2: thêm `[pause 3]`, thu `A1-05-lesson.mp3` bằng Voicebox ở tempo 0,85 (3:20), lấy `words.json`. Chờ Narron so giọng và nghe duyệt |
| 2026-12-23 | Review audio: lời, thời lượng, khoảng lặng, âm lượng đạt. Sửa `align_words.py` để từ không bắt đầu trong quãng lặng, tạo lại `words.json`. Vẫn chờ Narron nghe duyệt |
| 2026-12-23 | Narron nghe và duyệt audio, giữ bản Voicebox, không thu lại. Bước 2 xong. Tiếp theo là bước 3 |
| 2026-12-23 | Bước 3: chép động cơ phấn vào `animation/chalk/`, làm trang vẽ chung và `board.json` cho A1-05, xuất 8 ảnh mỗi khung và đoạn thử 21 giây. Chờ Narron xem trên điện thoại |
| 2026-12-23 | Narron hài lòng với đoạn thử, muốn bảng sáng hơn. Làm 3 màu mới để chọn |
| 2026-12-23 | Narron chọn bảng xanh lá. Xuất lại đoạn thử và ảnh tĩnh hai khung. Bước 3 xong. Tiếp theo là bước 4 |
| 2026-12-23 | Làm sớm tiếng phấn của bước 4 cho đoạn thử (`chalk/sfx.mjs`). Chờ Narron nghe |
| 2026-12-23 | Narron duyệt tiếng phấn. Bước 4: xuất hai video đầy đủ 3:20, phụ đề đốt vào hình, `.srt` tiếng Anh. Chờ Narron xem |
| 2026-12-23 | Narron duyệt cả hai video. Bước 4 xong. Tiếp theo là bước 5 |
| 2026-12-23 | Bước 5: thumbnail bảng phấn, tiêu đề, mô tả, caption, bài Facebook cho lesson A1-05. Chờ Narron duyệt và đăng |
| 2026-12-23 | Narron duyệt thumbnail và phần chữ của bước 5. Còn đăng video và gửi link |
| 2026-12-23 | Bước 6: viết SPEC lesson, `lesson/pair_status.py` kèm 10 test, đổi câu kết podcast thành "today's episode", cập nhật `AGENTS.md`. Script báo đúng 19 ID. Chờ Narron duyệt |
| 2026-12-23 | Review bước 6: test và 19 ID đạt, còn 4 chỗ cần sửa trong `pair_status.py` và 1 chỗ trong SPEC lesson (tracking mục 6.4). Chưa sửa |
| 2026-12-23 | Sửa hết các chỗ review nêu (17 test đạt). Bước 6 xong. Tiếp theo là bước 7. Bước 5 vẫn chờ Narron đăng và gửi link |
| 2026-12-23 | Bước 7: bốn skill xử lý hai bên (mục `Two sides` và `references/lesson.md`), thêm `plan`, `snapshot`, `verify` cho `pair_status.py` (20 test đạt). Chưa cho model chạy thử skill. Chờ Narron duyệt |
| 2026-12-23 | Review bước 7: 20 test đạt, còn 6 chỗ cần sửa và 5 chỗ nhỏ (tracking mục 7.5). Chưa sửa |
| 2026-12-23 | Sửa hết 11 chỗ review nêu, thêm bước kiểm liên kết vào hai skill `apply-*` (24 test đạt). Bước 7 xong. Tiếp theo là bước 8. Bước 5 vẫn chờ Narron đăng và gửi link |
| 2026-12-23 | Gộp bước 8 và 9 thành một lần chạy. Review giữa chừng: 19 kịch bản đã viết, 18 có audio, 1 video (đã cũ). 7 bài hoặc nhóm lượt cần sửa trước khi dựng tiếp (tracking mục 8.1) |
| 2026-12-24 | Review sau khi chạy xong: 19 kịch bản, 18 audio, 1 video. Các lượt nêu ở 8.1 chưa sửa, 6 lượt audio nghi đọc sai (tracking mục 8.2). Bước 8 và 9 chưa xong |
| 2026-12-24 | Narron hoãn NS-05 và NS-06. Sửa lời 10 bài, thu lại 15 lượt, lấy lại mốc từ. Dựng ảnh và đoạn thử A1-02 (tracking mục 8.3). Chờ Narron duyệt audio và bảng A1-02 |
| 2026-12-24 | Xuất video mẫu lesson A1-02 (hai khung, `.srt` tiếng Anh). Chốt lại: lesson chỉ có phụ đề tiếng Anh. Chờ Narron xem mẫu trước khi dựng các bài còn lại |
| 2026-12-24 | Narron bỏ lệnh hoãn NS-05, NS-06 và yêu cầu dựng hết. Xuất 15 video lesson còn lại (gồm dựng lại NS-02), đủ 20 lesson có video hai khung và `.srt` tiếng Anh. Chờ Narron nghe audio và xem video |
