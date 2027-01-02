# A2-04 — Quyết định khi chạy không người

- Chọn hai từ cảm xúc nào? Chọn worried và excited. Vì cùng có trong danh sách A2 Key, trái nghĩa nhau nên dễ dựng chuyện; happy đã có từ A1.
- Câu hỏi wh ở quá khứ gồm cả quá khứ đơn không? Có, thành mục D5. Vì ô chất liệu ghi «Câu hỏi wh ở quá khứ» và Core Inventory in mục đó ở A2 bằng câu có did.
- Lát podcast gồm mục nào? D4, U2, S2. Vì đó là lõi của «đang làm thì có việc xen vào».
- Có dạy việc lặp lại và thay đổi dần không? Không. Vì chỉ trang không ghi bậc in chúng.

## Viết podcast và lesson

- Chuyện và khách nào? Omar (Alexandria, 29 tuổi) mất nhẫn cầu hôn và nghi em trai; hướng khách tâm sự. Vì hỏi «lúc đó đang làm gì» là việc thật để khỏi đổ lỗi oan.
- Mỗi mục D4, U2, S2 có một lần dừng riêng không? Có, ba lần: việc xen vào với when, while, câu hỏi wh. Vì mỗi mục nghe ra ở một mốc khác.
- Podcast có được nói câu ngoài danh sách «Câu podcast dùng» không? Có, theo đúng các mẫu đã khoá. Vì một chuyện không dựng được chỉ bằng danh sách đó; dòng «không ghép thêm» được hiểu là cho câu mẫu của hai từ. Narron xem lại.
- Câu `What was I doing when you came in?` hỏi điều về chính người hỏi, có giữ không? Giữ. Vì Omar không nhớ tay mình làm gì, còn Hadi nhìn thấy.
- Câu chung nào? What were you doing? / I was studying. / I was very worried. Vì cả ba do file bài khoá và chuyện nói nguyên văn.
- Việc giao nghe? Dina cầm gì dưới mưa. Vì nằm giữa chuyện và không lộ chỗ tìm thấy nhẫn.
- Lesson có ví dụ ghép ngoài «Câu cho lesson» không? Có, ở phần thử làm và lượt kết, theo mẫu đã khoá (ride, riding lấy từ bảng chính tả). Vì một nửa đáp án phải là câu mới.
- Tiêu đề ba phần hay bốn phần có ID? Ba phần trong pair.md, như A2-03; khâu đăng thêm tiền tố.
- Thêm giọng Omar vào voicebox_voices.json không? Không sửa, vì ngoài vùng được ghi. Đề nghị `"Omar": {"kokoro": "am_michael"}` (các giọng nam đều đã dùng một lần, lấy giọng đầu danh sách) trước khi thu. `voices.json` không có trong repo; nếu thu bằng ElevenLabs thì thêm `"Omar": ""`.
- File tracking lesson để đâu? `auto/lesson-tracking.md`, vì `docs/tracking/` ngoài vùng được ghi.
- Có chờ duyệt kịch bản không? Không chờ; Narron duyệt trong pull request.

## Dữ liệu hình (chưa có giọng)

- Board có theo đúng cột Bảng của lesson.md không? Theo lời thu khi hai bên khác nhau: viết `it wasn't finished yet` thay cho `not finished yet` ở dòng 3, `was or were, and I N G` thay cho `was or were + ing`.
- Dòng 10 (thứ tự câu hỏi wh) vẽ thế nào? Giữ `What were you doing?`, gạch dưới từng từ, bên dưới đánh số bốn phần. Vì lời dòng 10 không đọc what / were / you / doing.
- Bảng từ dấu hiệu? Một cột có gạch ngang dưới từng dòng. Vì bảng hai cột cho chữ quá nhỏ trên điện thoại.
- Dòng 31 có vẽ cột ✗ ✓ không? Không; câu sai gạch bỏ ở trên, câu đúng ở dưới, chữ to. Vì hai cột cho chữ và dấu rất nhỏ.
- Thiếu hình không? Thêm `a204_moment`, `a204_going`, `a204_short`, `a204_two` vào page/figures.js và ô `a204_at` vào page/board.js (chỉ thêm). Hai file này ngoài thư mục ID: phải giữ chúng cùng board.json, không thì board không dựng được.
- Omar trông thế nào? Tóc xoăn đen, râu, áo xanh lá, gi-lê kem. Không vẽ tạp dề vì trong chuyện nó đang ở trong máy giặt.
- Đồng hồ ở đoạn nhớ lại? `Last night` và `5 years ago`; đoạn gặp Dina (dòng 57–64) không có lời nào chỉ thời gian nên đồng hồ giữ nguyên.

## Bộ đăng

- Dòng chuyện trên ảnh podcast? `Lost ring: ask before you blame`. Vì tóm cả chuyện (nhẫn mất, chuyện đồng hồ, hỏi trước khi trách).
- Lời kết podcast có nói `donate` và «links are in the description», nhưng `social_link.md` không có link donate. Có thêm không? Không, không bịa link; mô tả cũng không nhắc donate. Narron thêm link vào `social_link.md`, hoặc bỏ chữ donate trong lời thu trước khi thu.
