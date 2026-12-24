---
id: SPEC-lesson-video
companions: []
sources:
  - ../../../working-space/docs/lesson-di-cung-podcast.md
  - ../../../working-space/docs/tracking/lesson-A1-05-tracking.md
---

> **Hợp đồng của video lesson.** Viết từ những gì Narron đã duyệt ở A1-05. Hợp đồng podcast nằm ở `../spec-nguon-kich-ban/SPEC.md` và không áp dụng cho lesson: SPEC đó cấm biến cuộc nói thành bài giảng, còn lesson là bài giảng.

# Video lesson Narron

## Why

Mỗi ID có hai sản phẩm: podcast (một câu chuyện, học ngay trong chuyện) và lesson (một bài giảng ngắn trên bảng phấn). Lesson cho thấy cả hệ thống, hỏi người xem, rồi giao một việc để nghe trong podcast. TikTok là nền tảng chính, nên khung dọc là bản chính. Khung ngang cho YouTube xuất từ cùng dữ liệu.

## Capabilities

- **CAP-1 · File cặp**
  - **intent:** Trước khi viết, ghi những gì hai bên phải khớp ở `working-space/episodes/scenario/{ID}/pair.md`: ý chính, `## Câu chung` (1–3 câu đánh số), phần riêng mỗi bên, việc giao nghe, dòng `**Đáp án, không đưa vào lesson:**` kèm câu trong dấu `` `…` `` (đáp án đặt trong dấu `"…"`), hai tiêu đề, hai link.
  - **success:** `pair_status.py {ID}` báo `liên kết đạt`: câu chung có trong cả hai kịch bản, câu đáp án có trong podcast và không có trong lesson.
- **CAP-2 · Kịch bản**
  - **intent:** `lesson.md` là bảng `# | Lời Narron | Bảng`; file lời đọc `working-space/episodes/scenario/{ID}/script/{ID}-lesson.txt` sinh từ cột lời. Chỉ có Narron, tiếng Anh dễ, 400–550 từ. Dạy trục của file bài, tối đa ba điểm, chỉ dùng câu và quy tắc file bài đã khoá. Ví dụ đi trước quy tắc.
  - **success:** Đối chiếu **từng mục** với file bài rồi ghi vào file tracking `working-space/docs/tracking/lesson-{ID}-tracking.md`: mục nào đã dạy, mục nào cố ý bỏ và vì sao. Lời giải thích khớp với hình (điểm là cái bàn thì không chỉ vào cái ghế). Bảng chỉ viết chữ Narron nói, trừ phần tổng kết.
- **CAP-3 · Khung bài ngữ pháp**
  - **intent:** (1) Vấn đề, 15–20 giây, không chào dài. (2) Ý chính trong một câu và một hình, 15–20 giây. (3) Hai hoặc ba điểm, 100–150 giây: ví dụ, hình, quy tắc, chỗ hay sai. (4) Thử làm, 40–60 giây: ba câu hỏi, sau mỗi câu một dòng `[pause 3]` rồi mới có đáp án. (5) Nối sang podcast, 15–25 giây: nhắc ý chính, giao một việc để nghe.
  - **success:** Người đúng bậc làm được ba câu hỏi chỉ bằng những gì vừa học. Việc giao nghe chỉ hỏi điều lesson đã dạy, hoặc điều nghe được trong podcast. Lesson không kể kết chuyện và không nói trước đáp án.
- **CAP-4 · Khung khoá NS** (chưa làm thử, sẽ kiểm ở bước 8)
  - **intent:** Bài NS dạy một cách luyện nghe nói, nên lesson làm mẫu, không giảng ngữ pháp: (1) chỗ người học hay mắc khi luyện, (2) cách làm trong hai hoặc ba bước, viết lên bảng, (3) Narron làm mẫu một câu ngắn, chữ hiện theo nhịp nói, (4) người xem làm theo hai lượt, đúng cách của file bài: phương pháp nhắc lại sau thì `[pause …]` đứng sau câu mẫu, phương pháp nói cùng lúc (shadowing) thì `[pause …]` đứng trước để chuẩn bị rồi nói theo lượt kế, (5) giao một việc để nghe trong podcast. Cùng khoảng 400–550 từ.
  - **success:** Mức khẳng định giữ đúng như file bài NS: không biến lời một người học hay một nghiên cứu thành quy tắc chung.
- **CAP-5 · Audio**
  - **intent:** Voicebox, giọng Narron đã clone, `--engine voicebox --tempo 0.85`, ra `episodes/scenario/{ID}/audio/{ID}-lesson.mp3`. Sau đó lấy mốc từng từ vào `episodes/scenario/{ID}/video/{ID}-lesson/words.json` bằng `tools/align/align_words.py`. Khâu audio chỉ xong khi có cả hai file. `words.json` đổi thì video thành "đã cũ".
  - **success:** Máy chép lại từng lượt và so với kịch bản. Lượt đọc sai thì chỉ thu lại lượt đó rồi lấy lại `words.json`. Giọng, tên riêng và "I am" / "I'm" phải có người nghe. Narron duyệt audio.
- **CAP-6 · Bảng phấn**
  - **intent:** Mỗi ID chỉ viết `episodes/scenario/{ID}/video/{ID}-lesson/board.json` (viết, vẽ, gạch, lau, mốc theo "lượt:từ"). Trang vẽ, bộ hình và cách render dùng chung ở `tools/render/chalk/`. Bảng xanh lá, khung gỗ sáng, phấn trắng, một màu nhấn vàng. Chữ viết ra đúng lúc từ được nói. Câu sai được viết, gạch, lau, rồi viết từ đúng vào cùng chỗ. Câu hỏi có chỗ trống, đáp án chỉ viết khi Narron nói. Không có Narron trên màn hình.
  - **success:** Render báo `early 0`, không từ nào xong trễ quá 0,35 giây, `subtitles over chalk: none`. Xem ảnh cả bài vài giây một khung ở **cả hai khung**: không chữ hay hình chồng nhau, không để bảng trống lâu khi đang nói về một vật. Narron duyệt ảnh tĩnh và đoạn thử khoảng 20 giây có tiếng trước khi render cả bài.
- **CAP-7 · Video**
  - **intent:** `render.mjs … full vertical|landscape` ra `{ID}-lesson.vertical.mp4` (1080×1920) và `{ID}-lesson.mp4` (1920×1080), 30 fps. Tiếng phấn thật (CC0, `chalk/sfx/`) nằm dưới giọng, mức mặc định −36 dB. Phụ đề tiếng Anh vẽ vào hình **chỉ ở câu bảng không viết**; bản dọc kết thúc ở y = 1480. `render.mjs … srt` ra `.en.srt`. Video và `.en.srt` hoàn chỉnh nằm trong `publish/media/{ID}/lesson/{long,short}/`. Lesson chỉ có phụ đề tiếng Anh.
  - **success:** Thời lượng video khớp audio, nét cuối xong trước khi hết video, hai khung cùng nội dung. Narron duyệt cả hai.
- **CAP-8 · Đăng**
  - **intent:** Lesson có bộ riêng, không ghi đè podcast, trong `publish/media/{ID}/lesson/`: `long/` (video ngang, `.en.srt`, `wide.jpg` 3840×2160, `upload.md`, `link.md`, `post.md` cho Facebook) và `short/` (video dọc, `short.jpg` 2160×3840, `caption.md` cho TikTok và Reels). Ảnh là bảng phấn, không có Narron đứng, vẽ bằng `chalk/thumb.mjs` từ `thumb.json`, mỗi ảnh dưới 2 MB. Podcast cùng ID dùng chung bảng, 3 từ và 3 hình; cả hai có cặp tab `LESSON · PODCAST`, tab của video đó được đóng khung. Tiêu đề bốn phần ngăn bằng ` | `: `{ID} | Lesson | từ khoá ngữ pháp | nội dung dạy`, không quá 100 ký tự. Podcast dùng `{ID} | Podcast | chuyện | nội dung dạy và giọng`. Dòng đầu caption TikTok và bài Facebook cũng mở bằng tiền tố đó. Mô tả có bản tiếng Việt. URL chỉ chép từ `social_link.md` và `link.md`. Không nêu nước hay giọng vì lesson không có khách.
  - **success:** Đặt cạnh thumbnail podcast là nhận ra cùng một cặp, và vẫn phân biệt được hai video. Mô tả không nói đáp án của podcast. Link qua lại được điền sau khi cả hai tải lên ở chế độ riêng tư, rồi mới công khai. `đăng có` chỉ nghĩa là đủ ảnh và chữ; đã tải lên hay chưa thì xem dòng `link YouTube`.

## Constraints

- Thứ tự trong một lượt viết: file cặp, podcast, lesson, rồi kiểm tra liên kết. Podcast đi trước lesson vì chuyện khó uốn hơn bài giảng.
- Bên đã có thì chỉ đọc. Muốn làm lại một bên phải nói rõ.
  - Podcast có trước: lấy câu chung và việc giao nghe từ podcast, chỉ viết lesson.
  - Lesson có trước: chỉ viết podcast. Chuyện phải chứa đủ câu chung và chi tiết mà lesson đã giao nghe.
- Trạng thái lấy từ `working-space/tools/status/pair_status.py`, không tự suy ra trong từng skill. Làm xong khâu nào thì `record` khâu đó.
- Khâu "đã cũ" chỉ báo, không tự làm lại: tốn công và video có thể đã đăng.
- Code phấn chép từ lemo-opuscar (MIT) và font EMS Delight (OFL) được ghim ở `tools/render/chalk/PIN.json`. Không chép file `.md` của lemo-opuscar (CC BY-NC) vào repo.
- Mỗi khâu có một lần Narron duyệt: kịch bản, audio, ảnh tĩnh và đoạn thử, video, bộ đăng.

## Non-goals

- Không dạy hết file bài. Không có phần dạy từ vựng riêng.
- Không thêm Narron, khách hay mascot lên bảng.
- Không tự đăng bài.

## Success signal

`pair_status.py {ID}` báo đủ bốn khâu cho cả hai bên và `liên kết đạt`; Narron đã duyệt từng khâu.
