# Tracking: lesson A2-03

Bản viết lại ngày 2026-12-26, theo nhận xét của Narron trong `publish/media/A2-03/self-review.md`. Bản trước (451 từ, 3:27) chỉ dạy ever, never, been, vì đặc tả đã cắt thì này còn một cách dùng.

## File đã đọc

`spec.md`, `_bmad-output/specs/spec-lesson-video/SPEC.md`, skill narron-episode `references/lesson.md`, `script/A2-03.txt`, `tools/render/chalk/page/figures.js` và `board.js`.

## Đã làm

1. Viết lại đặc tả cho trọn thì này ở bậc A2, có bản đồ 17 mục.
2. Viết lại `lesson.md` và `script/A2-03-lesson.txt`: 45 lượt, 780 từ, ước chừng 6 phút 12 giây.
3. Vẽ lại bảng, sửa `pair.md`, tiêu đề, mô tả, bài đăng.
4. `pair_status.py A2-03`: liên kết đạt.

## Bản đồ, từng mục

Cột cuối trả lời: người chỉ nghe các lượt đó có tự nói được câu của mình không?

| Mã | Lượt dạy | Dùng được chưa |
| --- | --- | --- |
| D1 have, has và dạng thứ ba | 4, 5; hỏi lại ở 36, 37 | Được: có đủ I you we they và he she it |
| D2 rút gọn, 's là has | 6, 7 | Được |
| D3 phủ định, câu hỏi, trả lời ngắn | 8, 9 | Được, trả lời ngắn chỉ có ngôi I |
| C1 thêm -ed và chính tả | 11, 12 | Được, chỉ cho đúng các từ đã nêu |
| C2 V2 và V3 khác nhau | 13; hỏi lại ở 34, 35 | Được: go, see, do, eat, break |
| C3 V2 và V3 giống nhau, và be | 14, 15 | Được: lose, buy, have, meet, be |
| U1 trong đời, tính đến bây giờ | 17, 18 | Được |
| U2 kết quả bây giờ còn thấy | 19, 20 | Được: hai chuyện, máy tính và chìa khoá |
| U3 bây giờ vẫn đúng, for và since | 21, 22; hỏi lại ở 38, 39 | Được |
| S1 ever, never | 17, 18, 23 | Được |
| S2 just, already | 24 | Được |
| S3 yet | 25 | Được: câu hỏi và câu có not |
| S4 recently, before, today, this week | 26, 27 | Được |
| N1 yesterday, last week, a long time ago | 28, 29; hỏi lại ở 40, 41 | Được: có câu sai, câu đúng |
| L1 I have saw | 30 | Được |
| L2 I never been | 31 | Được |
| L3 been và gone | 32 | Được |

## Thiếu hoặc sai ở bản trước

| Narron ghi | Vì sao có lỗi | Đã sửa |
| --- | --- | --- |
| Chỉ có câu mẫu been, ever; không có I have fixed the issue, She has visited us | Đặc tả cắt thì này theo tên tập «Đã từng» | Ba cách dùng, tám dạng câu. `issue` không có trong danh sách từ A2 Key nên dùng `I've fixed the problem.` |
| Không có V1 V2 V3, -ed | Không bước nào đòi phần cách tạo | Lượt 10–15, ba cột trên bảng |
| Không có từ tín hiệu | Đặc tả để ngoài just, yet, for, since | Lượt 22–27. `a long time ago` đi với quá khứ đơn nên đứng ở phần không dùng, lượt 28–29 |
| Chưa rõ dùng khi nào | Chỉ dạy một cách dùng | Lượt 16–22, mỗi cách một đường thời gian |
| 1:29 gạch chữ is trước khi viết he is | Lệnh gạch trỏ vào chữ is đầu tiên của câu, ở «It is» | Công cụ vẽ từ chối gạch một chữ chưa được nói. Lượt 7 viết xong he is mới gạch |
| Nói podcast tiếp theo mà hình không ghi podcast nào | Không luật nào đòi | Hình cuối luôn là thẻ `Podcast A2-03` |

## Cố ý bỏ

| Mục | Lý do |
| --- | --- |
| Vế «so he can't go on holiday» của câu 4 trong `Câu cho lesson` | Lượt 7 dạy 's là has, thêm vế sau làm loãng |
| Trả lời ngắn ngôi he, she | Đặc tả ghi mới có một nguồn |
| Luật chung về gấp đôi phụ âm | Nguồn viết «usually», nên bài chỉ nói cách viết của stop |
| for đi được với quá khứ đơn | Không nói «có for thì phải dùng thì này», và dừng ở đó |

## Chưa kiểm

Chưa nghe giọng thật. Thời lượng là ước tính từ số từ; `words.json` hiện là thời điểm ước tính, stage 2 ghi đè bằng thời điểm thật.

## Bài học cho workflow

| Bài học | Đã đưa vào đâu |
| --- | --- |
| Tên tập không được thu hẹp ngữ pháp | `lesson-academic-spec`: trục dạy trọn, `level-inventory.md` cho biết bậc này gồm gì |
| Cần một danh sách để máy đếm được phần thiếu | Bản đồ sáu phần trong đặc tả; `pair_status.py map {ID}` và khâu viết đều kiểm |
| Lesson đi theo podcast quá sát | Tối đa một phần tư số lượt dùng từ của podcast; SPEC lesson ghi bài đứng một mình |
| Trang web xếp just, already ở B1–B2 không có nghĩa là hai từ đó thuộc B1 | `level-inventory.md`: danh sách của bậc thắng nhãn của trang |
| Lệnh gạch, gạch dưới có thể chạy trước chữ | `board.js` báo lỗi và dừng |
| Bảng khớp với thời điểm ước tính, nhưng giọng thật nhanh chậm khác là lệnh xoá cắt vào chữ đang viết (thử 24 kiểu đọc, vỡ cả 24) | Khăn lau tự chờ chữ viết xong; `render.mjs … speeds` thử 8 kiểu đọc, stage 1 kiểm ở bước `visuals` |
