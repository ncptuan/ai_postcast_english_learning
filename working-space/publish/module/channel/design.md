# Ảnh kênh YouTube — Narron English Podcast

Bố cục các ảnh của kênh. Luật kích thước và file nằm ở `../setup.md`. File ảnh xuất ra nằm trong thư mục này.

Người xem gặp ảnh đại diện bằng móng tay, banner thành một dải mỏng, thumbnail trong một hàng video. Mỗi bức chỉ giữ thứ còn đọc được ở cỡ đó.

## Màu

| Việc | Màu |
| --- | --- |
| Nền | `#e9e4da`, giấy của tờ nhân vật |
| Chữ | `#2a1a1f` |
| Áo | `#e25b3a`, chỉ trên người Narron |

Chữ đậm, cùng họ chữ với nhãn trên tờ nhân vật. Nền phẳng, đặc, không trong suốt.

Hai ảnh hiện có vẽ theo hình Narron cũ (trước 2026-12-25). Script vẽ chúng đã gỡ cùng RicksClips; muốn đổi ảnh thì vẽ lại bằng nhân vật phấn trong `tools/render/podcast/people.js`.

## Cắt mặt

Dùng cả người Narron, mặt trước, từ đỉnh tóc đến hai bàn chân. Tai nghe nằm trọn trong khung, chừa một khoảng giấy quanh tai nghe và quanh chân. Mặt giữ nét đang nghe. Không cốc.

Hai ảnh trên dùng cùng một kiểu cắt này. Thumbnail không có Narron đứng.

## `avatar.png`

PNG vuông, cạnh 1024 px. Cạnh 1024 là cỡ làm file, không phải số trên trang Help.

Không chữ. Nền giấy, để mặt trắng và áo san hô không chìm. Chừa giấy quanh tai nghe vì trang kênh vẽ ảnh thành hình tròn và cắt bốn góc.

## `banner.png`

PNG 2560×1440 px. Nền giấy phủ kín.

Cả người Narron, kể cả hai chân, và dòng chữ nằm trong hộp giữa, khoảng 1544×423 px. Hộp này là phép tính 1235×338 nhân 1,25, không phải số trên trang Help. Ngoài hộp chỉ còn giấy.

Narron bên trái. Bên phải, một dòng:

```text
Everyday English, for listening
```

Không dòng thứ hai. Không viết lại tên kênh. Không bóng, không viền, không khung.

## Thumbnail

Mỗi ID có hai bộ trong `publish/media/{ID}/`: `podcast/` và `lesson/`. Trong mỗi bộ, `long/wide.jpg` là 3840×2160, `short/short.jpg` là 2160×3840. Cả hai vẽ bằng `tools/render/chalk/thumb.mjs` từ một file `episodes/scenario/{ID}/video/{ID}-lesson/thumb.json`.

Hai bộ phải nhìn phát là biết cùng một cặp:

| | Lesson | Podcast |
| --- | --- | --- |
| Nền bảng phấn, 3 từ, 3 hình | giống nhau | giống nhau |
| Tab trên cùng `LESSON · PODCAST` | đóng khung `LESSON`, vàng | đóng khung `PODCAST`, san hô |
| Viền | gỗ | san hô `#e25b3a`, màu áo Narron |
| Dòng dưới | một câu hỏi | câu chuyện, tối đa sáu từ |

Cả hai ảnh ghi mã tập, ví dụ `A1-02`: ảnh ngang ở góc trên trái, ảnh dọc ở trên cặp tab. `thumb.mjs` lấy mã từ tên thư mục. Không viết tên kênh, không thêm cấp độ hay số nào khác. Góc dưới bên phải ảnh ngang để trống cho đồng hồ thời lượng.

Ảnh dọc bị khung chọn ảnh bìa và lưới trang cá nhân cắt còn phần giữa 3:4. Ở cỡ 1080×1920, 240 px trên cùng và 240 px dưới cùng bị mất, nên mọi chữ và hình nằm giữa y 280 và 1640. `thumb.mjs` báo lỗi nếu có nét lọt ra ngoài.
