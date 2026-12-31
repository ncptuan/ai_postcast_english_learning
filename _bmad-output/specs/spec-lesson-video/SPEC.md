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

Mỗi ID có hai sản phẩm: podcast (một câu chuyện, học ngay trong chuyện) và lesson (một bài giảng trên bảng phấn). **Lesson là bài học chung, đứng một mình:** người chưa nghe podcast xem xong vẫn dùng được điểm ngữ pháp đó cho chuyện của mình. Nó dạy trọn điểm ngữ pháp ở bậc của hàng, không dạy lại những câu podcast đã có. Podcast là chỗ gặp lại một lát của bài trong đời thật. Lesson hỏi người xem, rồi giao một việc để nghe trong podcast. TikTok là nền tảng chính, nên khung dọc là bản chính. Khung ngang cho YouTube xuất từ cùng dữ liệu.

## Capabilities

- **CAP-1 · File cặp**
  - **intent:** Trước khi viết, ghi những gì hai bên phải khớp ở `working-space/episodes/scenario/{ID}/pair.md`: ý chính, `## Câu chung` (1–3 câu đánh số), phần riêng mỗi bên, việc giao nghe, dòng `**Đáp án, không đưa vào lesson:**` kèm câu trong dấu `` `…` `` (đáp án đặt trong dấu `"…"`), hai tiêu đề, hai link.
  - **success:** `pair_status.py {ID}` báo `liên kết đạt`: câu chung có trong cả hai kịch bản, câu đáp án có trong podcast và không có trong lesson. Câu chung và việc giao nghe là chỗ duy nhất lesson dựa vào podcast.
- **CAP-2 · Kịch bản**
  - **intent:** `lesson.md` là bảng `# | Lời giảng | Bảng`; file lời đọc `working-space/episodes/scenario/{ID}/script/{ID}-lesson.txt` sinh từ cột lời. Chỉ có một người nói, nhãn `Teacher:`, tiếng Anh dễ, 550–950 từ. **Dạy trọn trục của hàng ở bậc đó:** mọi mục trong `## Bản đồ bài giảng` của file bài, không chỉ lát mà podcast dùng. Dạng và quy tắc chỉ lấy từ file bài. Câu ví dụ là câu file bài đã khoá, hoặc câu ghép từ mẫu đã khoá với từ trong bậc. Ví dụ lấy từ nhiều chuyện đời thường khác nhau, và khi trục là một dạng động từ thì có ít nhất năm động từ. Ví dụ đi trước quy tắc. Câu sai luôn được báo là sai ngay lúc nó xuất hiện, kể cả ở phần mở đầu: Teacher nói `Don't say`, hoặc bảng gạch câu đó trước khi sang ý khác. Người trong podcast được giới thiệu là ai (`a new student, Aino`) trước khi gọi bằng tên. Từ nhỏ đang được dạy không đứng trần ở đầu câu, vì tai nghe nhầm thành lời nói thường: nói `The word but shows a different idea`, không nói `But shows a different idea`.
  - **success:** Xem xong, người học đúng bậc trả lời được sáu câu: nó trông thế nào, làm ra nó thế nào, dùng khi nào, từ nào đi cùng, khi nào không dùng, hay sai chỗ nào. `pair_status.py {ID}` không báo mục bản đồ nào chưa nói, và không quá một phần tư số lượt dùng từ mới của podcast. Đối chiếu **từng mục** với file bài rồi ghi vào file tracking `working-space/docs/tracking/lesson-{ID}-tracking.md`. Lời giải thích khớp với hình (điểm là cái bàn thì không chỉ vào cái ghế).
- **CAP-3 · Khung bài ngữ pháp**
  - **intent:** (1) Vấn đề, 10–20 giây, không chào dài. (2) Ý chính trong một câu và một hình, 15–25 giây. (3) Bản đồ, 180–300 giây, theo thứ tự: dạng, cách tạo, dùng khi nào, từ nhận dạng, khi nào không dùng và lỗi hay gặp. Mỗi phần mở bằng một câu ngắn cho biết đang ở phần nào, rồi ví dụ, quy tắc, chỗ hay sai. (4) Thử làm, 40–80 giây: ba đến năm câu hỏi, mỗi câu hỏi một phần khác của bản đồ, sau mỗi câu một dòng `[pause 3]` rồi mới có đáp án. Lượt đáp án kết bằng cả câu đúng. Ít nhất một nửa số câu hỏi dùng câu mà bài chưa nói, để người xem phải áp dụng chứ không chỉ nhớ lại. (5) Nối sang podcast, 15–25 giây: nhắc ý chính, giao một việc để nghe.
  - **success:** Người đúng bậc làm được các câu hỏi chỉ bằng những gì vừa học. Việc giao nghe chỉ hỏi điều lesson đã dạy, hoặc điều nghe được trong podcast. Lesson không kể kết chuyện và không nói trước đáp án.
- **CAP-4 · Khung khoá NS**
  - **intent:** Bài NS dạy một cách luyện nghe nói. Người xem làm được ngay trong video, rồi **ngày mai tự làm lại được**. Kể cho họ biết ai đã nghiên cứu gì không phải mục đích. Theo thứ tự: (1) Chỗ người học hay mắc khi luyện. (2) Cách làm trong hai hoặc ba bước, viết thành danh sách trên bảng; danh sách đứng yên tới khi nói xong cả danh sách. Từ khó (`clip`, `script`, `chunk`) được giải nghĩa bằng một câu dễ trước khi dùng. (3) Teacher làm mẫu một câu ngắn, chữ hiện theo nhịp nói. (4) Người xem làm theo ít nhất hai lượt, đúng cách của file bài: phương pháp nhắc lại sau thì `[pause …]` đứng sau câu mẫu, phương pháp nói cùng lúc (shadowing) thì `[pause …]` đứng trước để chuẩn bị rồi nói theo lượt kế. (5) **Ngày mai:** lấy đoạn nào, dài bao nhiêu, làm mấy bước, mấy lần, và nhìn vào đâu để biết là được. Viết lên bảng thành danh sách để chép. Con số nào nguồn không in thì nói là gợi ý để bắt đầu (`Start with three times.`), không nói thành quy tắc. Những lời khuyên nguồn không in đứng riêng trong file bài, ở mục `## Lời hướng dẫn của Narron cho lesson`, và lesson không gán chúng cho người viết hay nghiên cứu nào. (6) Giao một việc để nghe trong podcast. Khoảng 400–650 từ. Câu kể nghiên cứu hay kể lời một người học: nhiều nhất ba câu trong cả bài. File bài nói về kết quả đo chứ không khoá một cách luyện (như NS-05, NS-06) thì gom kết quả thành một ý dễ hiểu, rồi rút ra hai việc nhỏ để người xem làm.
  - **success:** Tắt video, người xem nói được: ngày mai tôi lấy gì, làm mấy bước, mấy lần. `pair_status.py {ID}` thấy có câu nói về `tomorrow`. Mức khẳng định giữ đúng như file bài NS: không biến lời một người học hay một nghiên cứu thành quy tắc chung.
- **CAP-5 · Audio**
  - **intent:** Voicebox, giọng Anh Mỹ chuẩn khai trong `tools/voice/lesson_voices.json` (Kokoro), không dùng giọng Narron đã clone; giọng Narron chỉ dành cho podcast. Nhãn trong kịch bản là `Teacher:`; lời không bao giờ xưng "I'm Narron". `--engine voicebox --tempo 0.85`, ra `episodes/scenario/{ID}/audio/{ID}-lesson.mp3`. Sau đó lấy mốc từng từ vào `episodes/scenario/{ID}/video/{ID}-lesson/words.json` bằng `tools/align/align_words.py`. Khâu audio chỉ xong khi có cả hai file. `words.json` đổi thì video thành "đã cũ". Trước những câu mở đầu bằng một lần lau bảng, máy thêm khoảng lặng ngắn để dòng cuối đứng đủ 1 giây (`render.mjs … holds` tính, `render_dialogue.py --gaps` thêm). Lời không đổi.
  - **success:** Máy chép lại từng lượt và so với kịch bản. Giọng này đọc cùng một câu luôn y hệt, nên lượt đọc sai phải sửa lời lượt đó, thu lại rồi lấy lại `words.json`. Giọng, tên riêng và "I am" / "I'm" phải có người nghe. Narron duyệt audio.
- **CAP-6 · Bảng phấn**
  - **intent:** Mỗi ID chỉ viết `episodes/scenario/{ID}/video/{ID}-lesson/board.json` (viết, vẽ, gạch, lau, mốc theo "lượt:từ"). Trang vẽ, bộ hình và cách render dùng chung ở `tools/render/chalk/`. Bảng xanh lá, khung gỗ sáng, phấn trắng, một màu nhấn vàng. Chữ viết ra đúng lúc từ được nói. Câu sai được viết, gạch, lau, rồi viết từ đúng vào cùng chỗ. Câu hỏi có chỗ trống, đáp án chỉ viết khi Teacher nói. Bảng chỉ viết chữ Teacher nói; ba thứ được viết mà không nói là số thứ tự, đầu cột (như V1 V2 V3), và thẻ podcast. **Cảnh cuối luôn là thẻ podcast có mã tập**, vẽ bằng lệnh `card`. Dạng động từ và từ nhận dạng lên bảng thành cột. Câu khẳng định, phủ định, câu hỏi và trả lời ngắn có một lúc đứng cạnh nhau. Bảng tổng kết có ít nhất một câu mẫu đầy đủ, không chỉ từ rời. Không có Narron trên màn hình.
  - **success:** Render báo `early 0`, không từ nào xong trễ quá 0,35 giây, `subtitles over chalk: none`, `chalk on chalk: none`, `wiped too soon: none` (chữ hay hình viết xong phải đứng ít nhất 1 giây). Máy từ chối bảng thiếu thẻ podcast, bảng gạch hay viết đè lên một từ chưa có trên bảng, và chữ tô màu không trùng cả dấu câu với chữ trắng bên dưới. Xem ảnh cả bài vài giây một khung ở **cả hai khung**: không chữ hay hình chồng nhau, không để bảng trống lâu khi đang nói về một vật. Narron duyệt ảnh tĩnh và đoạn thử khoảng 20 giây có tiếng trước khi render cả bài.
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
- File bài làm trước 2026-12-26 không có bản đồ. Lesson **đã đăng** thì giữ nguyên. Lesson **chưa đăng** thì làm lại theo hợp đồng này: thêm bản đồ vào file bài, viết lại lesson từ bản đồ, giữ nguyên podcast và `## Câu chung`. Việc giao nghe chỉ đổi khi nó hỏi đúng chỗ bản đồ bắt lesson phải dạy.

## Non-goals

- Không dạy phần mà hàng khác của planning giữ. Không có phần dạy từ vựng riêng.
- Không lấy podcast làm giới hạn của bài: "podcast không có câu này" không phải lý do để bỏ một mục.
- Không thêm Narron, khách hay mascot lên bảng.
- Không tự đăng bài.

## Success signal

`pair_status.py {ID}` báo đủ bốn khâu cho cả hai bên và `liên kết đạt`; Narron đã duyệt từng khâu.
