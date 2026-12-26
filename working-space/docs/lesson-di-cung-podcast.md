# Lesson đi cùng podcast: kế hoạch

Cập nhật: 2026-12-23. Trạng thái: **đã chốt thiết kế.** Tiến độ thực hiện nằm ở [lesson-plan-thuc-hien.md](lesson-plan-thuc-hien.md).

> **Từ 2026-12-26, mục 5 và mục 6 không còn đúng.** Lesson dạy trọn bài (dạng, cách tạo, dùng khi, từ đi kèm, không dùng khi, lỗi), dài khoảng 5 đến 7 phút, xem được mà không cần nghe podcast. Luật đang dùng: [SPEC lesson](../../_bmad-output/specs/spec-lesson-video/SPEC.md).

## 1. Tóm tắt

- Mỗi ID có hai video: **lesson** (3–5 phút, Narron giảng bằng hình vẽ) và **podcast** (chuyện của Narron và khách). Lesson để hiểu, podcast để gặp bài trong đời thật.
- Các flow viết, làm video và làm thumbnail **xử lý cả hai trong cùng một lượt**. Bên nào có rồi thì bỏ qua, bên nào thiếu thì làm (mục 3).
- Hai bên liên kết với nhau qua một file chung cho mỗi ID, gọi là **file cặp** (mục 4).
- Hình bài giảng vẽ bằng **lemo-opuscar**, phong cách Chalkboard. Podcast vẫn dùng renderer hiện tại (mục 7).
- **Khung dọc cho TikTok là bản chính.** Khung ngang cho YouTube xuất từ cùng bộ hình, không vẽ lại.

## 2. Quyết định đã chốt

| Việc | Chốt |
|---|---|
| Ngôn ngữ lesson | Tiếng Anh dễ, chỉ phụ đề tiếng Anh |
| Dạng đăng | Hai video riêng, dẫn link qua lại |
| Nơi để kịch bản lesson | `working_space/lesson/` |
| Câu kết podcast | Tập mới nói "today's episode" thay cho "today's lesson". Tập đã thu giữ nguyên |
| Cách chạy | Một lượt, hai sản phẩm, tự kiểm tra bên nào đã có |
| Từ khoá tiêu đề | Lesson giữ từ khoá ngữ pháp. Podcast mới mở bằng câu chuyện. Hai tiêu đề được viết cùng lúc |
| Công cụ vẽ lesson | lemo-opuscar |
| Review | Một lượt review chấm cả hai kịch bản |
| Nền tảng chính | TikTok, nên khung dọc là bản chính |
| Nhịp chữ và lời | Nói tới đâu, phấn viết tới đó. Không hiện sẵn chữ rồi mới giảng |
| Narron trên màn hình lesson | Không có. Chỉ có giọng Narron và bảng |
| ID cũ chưa có lesson | Chạy lại flow để làm bù, gồm cả khoá NS |

## 3. Flow hai lượt (phần quan trọng nhất)

### 3.1. Quy tắc chung

Người dùng gọi flow với một ID, ví dụ `A1-05`. Flow không hỏi "podcast hay lesson". Nó làm theo thứ tự:

1. **Kiểm tra** trạng thái của podcast và lesson ở đúng khâu này.
2. **Báo một dòng** trước khi làm, ví dụ: `A1-05 · viết: podcast đã có, bỏ qua · lesson chưa có, sẽ viết`.
3. **Làm** những bên còn thiếu.
4. **Kiểm tra liên kết** giữa hai bên (mục 4).
5. **Báo kết quả riêng từng bên**: đã làm, đã có, hoặc chưa làm được và vì sao.

### 3.2. Bốn trường hợp

| Podcast | Lesson | Flow làm gì |
|---|---|---|
| Chưa có | Chưa có | Lập file cặp, rồi làm cả hai |
| Đã có | Chưa có | Chỉ làm lesson. Đọc podcast để lấy câu chung. **Không sửa podcast** |
| Chưa có | Đã có | Chỉ làm podcast. Chuyện phải chứa các câu chung và chi tiết mà lesson đã giao nghe. **Không sửa lesson** |
| Đã có | Đã có | Không làm gì, chỉ kiểm tra liên kết và báo kết quả |

### 3.3. "Đã có" nghĩa là gì

Xét từng khâu riêng. Có kịch bản không có nghĩa là có video.

| Khâu | Podcast đã có khi đủ | Lesson đã có khi đủ |
|---|---|---|
| Viết | `lesson_plan/{course}/conversations/{ID}/scenario.md`, `guest_into.md`, `dialogue/episodes/{ID}.txt` | `lesson/{course}/{ID}/lesson.md`, `dialogue/episodes/{ID}-lesson.txt` |
| Audio | `dialogue/out/{ID}.mp3` | `dialogue/out/{ID}-lesson.mp3` và `animation/{ID}-lesson/words.json` |
| Video | `animation/{ID}/{ID}.mp4` và `{ID}.vertical.mp4` | `animation/{ID}-lesson/{ID}-lesson.vertical.mp4` và `{ID}-lesson.mp4` |
| Đăng | `chanel_management/youtube/{ID}/`: `wide.png`, `short.png`, `upload.md`; thêm bài TikTok và Facebook | `chanel_management/youtube/{ID}-lesson/`: `wide.png`, `short.png`, `upload.md`; thêm bài TikTok và Facebook |

Mọi đường dẫn nằm trong `working_space/`. Hậu tố `-lesson` để hai bên không ghi đè nhau.

Ngoài "có" và "chưa có" còn ba trạng thái dễ gây lỗi:

| Trạng thái | Ví dụ | Flow xử lý |
|---|---|---|
| Làm dở | Có `scenario.md`, thiếu file txt | Nêu file thiếu và chỉ làm nốt phần đó |
| Đã cũ | Kịch bản sửa sau khi thu audio | Báo cho người dùng. **Không tự làm lại**, vì tốn phí và có thể video đã đăng |
| Thiếu đầu vào | Gọi khâu video khi lesson chưa có mp3 | Làm xong bên kia, rồi báo bên này cần gì |

Để biết "đã cũ", mỗi khâu ghi lại mã băm của file đầu vào nó đã dùng. Không dựa vào ngày sửa file, vì git làm đổi ngày. Các tập làm trước đây không có mã băm thì coi là "đã có".

### 3.4. Quy tắc an toàn

- Bên đã có thì **chỉ đọc**. Muốn làm lại phải nói rõ, ví dụ "làm lại lesson A1-05".
- Muốn một bên thì nói "chỉ lesson" hoặc "chỉ podcast". Không nói gì thì mặc định là cả hai.
- Một bên lỗi không làm hỏng bên kia. Bên xong vẫn được giữ, chạy lại chỉ làm phần thiếu.
- Flow chỉ làm những ID được gọi. Nó không tự làm thêm ID khác.

**Làm bù cho các ID cũ:** gọi flow với một danh sách, ví dụ "viết A1-01 đến A1-04", hoặc "viết cho mọi ID chưa có lesson". Flow in danh sách bên còn thiếu, rồi làm lần lượt từng ID. Podcast có sẵn nên chỉ lesson được viết. Khoá NS chạy cùng cách này, với khung lesson riêng ở mục 5.

Nên làm bù từng khâu: viết và review xong một nhóm nhỏ rồi mới thu audio, để không trả phí cho kịch bản còn phải sửa.

### 3.5. Một script kiểm tra dùng chung

Việc kiểm tra nên nằm trong một script, ví dụ `pair_status.py {ID}`, trả về trạng thái từng bên ở từng khâu. Mọi skill gọi script này. Nếu mỗi skill tự mô tả cách kiểm tra, chúng sẽ lệch nhau dần.

Script này cũng thay cho ý tưởng thêm cột Lesson vào `planning.md`: trạng thái đọc từ file thật nên không bị sai do quên cập nhật.

### 3.6. Skill nào phải đổi

| Skill | Thay đổi |
|---|---|
| `narron-episode` | Lập file cặp, viết kịch bản podcast và lesson |
| `review-narron-episode` | Review cả hai và phần liên kết. Lesson dùng tiêu chí riêng (mục 6) |
| `narron-video` | Podcast dùng renderer cũ, lesson dùng lemo-opuscar |
| `narron-thumbnail` | Hai bộ ảnh, hai tiêu đề, link qua lại. Đổi quy tắc tiêu đề của podcast mới |
| `narron-listener-review` và các skill chấm lại, áp review | Giữ cho podcast. Tiêu chí của chúng là chuyện và hội thoại |

**Review chạy một lượt cho cả hai**, nhưng ra hai kết luận riêng và một kết luận về liên kết:

- Podcast chấm theo chuyện và hội thoại như hiện nay. Lesson chấm theo mục 6.
- Một bên có thể đạt khi bên kia chưa đạt.
- Podcast đã thu audio thì không chấm lại. Review chỉ đọc nó để kiểm tra lesson và liên kết.

**Tên skill: đề xuất giữ nguyên.** Quy ước "episode" là một ID gồm cả podcast và lesson, rồi ghi rõ trong phần mô tả của skill và thêm các câu gọi như "viết lesson", "review lesson". Đổi tên thì phải sửa cả ba bản sao của skill và những skill khác đang nhắc tới tên đó.

Khâu audio hiện là lệnh chạy tay, không có skill. Tạm giữ như vậy: sau khi viết xong, flow in ra lệnh thu cho từng bên còn thiếu.

Các `SKILL.md` hiện đã dài. Quy tắc lesson nên nằm ở file `references/lesson.md` riêng, chỉ đọc khi có lesson cần làm. Sửa trong `skills/` rồi chép sang `.claude/skills/` và `.agents/skills/`.

## 4. Liên kết giữa hai video

File cặp: `working_space/lesson/{course}/{ID}/pair.md`. Đây là nơi duy nhất ghi những gì hai bên phải khớp nhau.

| Mục | Ví dụ A1-05 |
|---|---|
| Ý chính, một câu | in: bên trong. on: bề mặt hoặc con phố. at: một điểm hoặc chỗ của một việc |
| Câu chung, 1–3 câu | They live in Helsinki. Our shop is on the High Street. Come and sit at the table. |
| Chỉ lesson dạy | on the desk, on the bus, at school, at work, so sánh ba từ |
| Chỉ podcast có | Chỉ đường tới cửa hàng, việc sửa tờ giấy |
| Việc giao nghe | Trên tờ giấy có một từ sai. Từ nào? |
| Đáp án, kèm câu trong podcast | "The hotel is in the left." sửa thành "on the left" |
| Hai tiêu đề | Lesson mở bằng ngữ pháp, podcast mở bằng chuyện |
| Hai link YouTube | Điền sau khi tải lên |

**Thứ tự trong một lượt viết:** file cặp, podcast, lesson, rồi kiểm tra liên kết. Tất cả nằm trong cùng một lần chạy. Podcast đi trước vì chuyện khó uốn hơn bài giảng.

**Kiểm tra liên kết:**

- Mỗi câu chung có trong cả hai kịch bản.
- Đáp án của việc giao nghe có thật trong lời podcast.
- Lesson không kể kết chuyện và không nói trước đáp án.
- Hai bên không dạy trái nhau.

**Khi sửa một bên sau này**, flow chạy lại phần kiểm tra. Nếu một câu chung bị mất, flow báo và đề xuất cách sửa, không tự sửa bên kia.

**Link khi đăng:** mỗi mô tả cần link của video kia, nhưng link chỉ có sau khi tải lên. Cách làm: tải cả hai ở chế độ riêng tư, lưu link vào `link.md` của từng bên, chạy lại flow thumbnail để điền link, rồi mới công khai. Hiện chỉ A1-01 có `link.md`.

## 5. Vai trò và khung lesson

Podcast **vẫn đứng một mình** theo SPEC (CAP-1). Không bỏ các lần dừng giảng và không bắt xem lesson trước.

| Lesson | Lần dừng trong podcast |
|---|---|
| Cho thấy cả hệ thống, đặt các dạng cạnh nhau | Chỉ nói về câu vừa nghe |
| Có câu hỏi và khoảng lặng để người xem trả lời | Không hỏi bài |
| Không kể chuyện | Nằm trong chuyện |

| Phần của lesson | Thời lượng | Nội dung |
|---|---|---|
| 1. Vấn đề | 15–20 giây | Một chỗ người học hay lẫn. Không chào dài |
| 2. Ý chính | 15–20 giây | Cả bài trong một câu và một hình |
| 3. Hai hoặc ba điểm | 100–150 giây | Mỗi điểm: ví dụ, hình, quy tắc, chỗ hay sai |
| 4. Thử làm | 40–60 giây | Ba câu hỏi, mỗi câu lặng 3 giây rồi mới có đáp án |
| 5. Nối sang podcast | 15–25 giây | Nhắc ý chính, giao một việc để nghe |

Quy tắc viết:

- **400–550 từ**, đọc chậm hơn podcast. Các tập hiện có đang ở 146–181 từ/phút, khá nhanh cho người mới.
- Dạy trục của hàng, tối đa ba điểm. Không cố dạy hết đặc tả.
- Chỉ dùng câu và quy tắc đặc tả đã khoá. Mục "Chỗ dạy sai nếu trộn dạng" là nguồn cho phần chỗ hay sai.
- Ví dụ đi trước quy tắc. Từ mới của tập nằm trong câu ví dụ khi hợp, không có phần dạy từ riêng.

**Khung lesson cho khoá NS.** Các bài này dạy một cách luyện nghe nói, ví dụ NS-02 là nói cùng lúc với audio, NS-03 là nhắc lại sau khi người nói dừng. Lesson phải làm mẫu, không giảng ngữ pháp:

| Phần | Nội dung |
|---|---|
| 1. Vấn đề | Chỗ người học hay mắc khi luyện |
| 2. Cách làm | Hai hoặc ba bước, viết lên bảng |
| 3. Narron làm mẫu | Một câu ngắn, chữ hiện theo nhịp nói |
| 4. Người xem làm theo | Hai lượt, có khoảng lặng |
| 5. Nối sang podcast | Giao một việc để nghe |

Đặc tả NS dựa nhiều vào lời của từng người học và vài nghiên cứu. Lesson phải giữ đúng mức đó, không biến lời một người thành quy tắc chung. NS-05 (thước phát âm) và NS-06 (fluency trong 45 giây) khó đưa vào khung này nhất, nên làm sau cùng.

Lesson cần một hợp đồng riêng, ngắn, ví dụ `_bmad-output/specs/spec-lesson-video/SPEC.md`. Không gộp vào SPEC podcast, vì SPEC đó cấm biến cuộc nói thành bài giảng.

## 6. Tiêu chí review lesson

1. Mọi quy tắc và ví dụ có trong đặc tả đã khoá.
2. Không có câu dễ mà sai.
3. Tắt tiếng, chỉ nhìn hình, vẫn hiểu ý chính.
4. Người đúng bậc làm được ba câu hỏi chỉ bằng những gì vừa học.
5. Phần kiểm tra liên kết ở mục 4 đạt.

Với bản thử, nên nhờ thêm 2–3 người học A1 thật xem.

## 7. Hình bài giảng bằng lemo-opuscar

### 7.1. Thư viện

- Nằm ở `~/lemo-opuscar` (thư mục home), không phải trong repo này. Đang ở commit `439b98a`, đúng bản mà `ai-historical-video` ghim.
- Nó mở một trang HTML bằng trình duyệt ẩn, chụp từng khung hình rồi ghép thành video. Trang chỉ cần có `window.DUR`, `window.READY` và `window.render(t)`. Vì hình tính từ thời gian `t`, render lại luôn ra kết quả giống nhau.
- Hai dự án đang dùng chung một thư mục. Repo này nên có file ghim riêng, và không cập nhật thư viện khi chưa thử lại cả hai.
- Giấy phép: code theo MIT; video làm ra là của mình, kể cả thương mại. File `.md` theo CC BY-NC, có thêm quyền dùng để làm phim của mình. Không chép các file `.md` đó vào repo công khai.

### 7.2. Phong cách: Chalkboard

Narron đề xuất Chalkboard. Sau khi đọc mã và thử vẽ, đây là lựa chọn hợp nhất, và thay cho đề xuất Sketchnote trước đó.

| Phong cách | Hợp ở đâu | Vướng ở đâu |
|---|---|---|
| **Chalkboard** | Hướng dẫn của thư viện ghi nó hợp với bài học ngắn về một ý. Có sẵn động tác viết câu sai, lau đi, viết câu đúng vào cùng chỗ. Trang vẽ nhận mọi cỡ khung | Chữ Latin trong bản mẫu mảnh và nhỏ |
| Sketchnote | Cả bài thành một trang tổng kết đẹp | Trang mẫu cố định 1920×1080. Chữ cần xử lý trước từng ký tự |
| Whiteboard | Vẽ sơ đồ, camera đi giữa các ý | Hợp với việc giải thích cách một thứ hoạt động hơn là một điểm ngữ pháp |
| Tablet Sketch | Hình màu, thân thiện | Mạnh về vẽ tranh hơn là viết câu |
| Stick-figure | Diễn tả tình huống giữa người với người | Ít chỗ cho câu ví dụ |

Động tác viết sai, lau, viết đúng khớp với phần "chỗ hay sai" của lesson: viết *They live on Helsinki*, lau **on**, viết **in**.

Quy tắc khi dùng:

- Phấn trắng cho chữ và hình, **một** màu phấn cho từ đang học.
- Chữ to và nét đậm hơn bản mẫu. Bản mẫu có hai chữ Hán lớn nên chữ tiếng Anh chỉ là chú thích nhỏ; ở đây tiếng Anh là nội dung chính.
- Chép phần động cơ vẽ của Chalkboard (giấy phép MIT) vào repo và viết trang riêng. Bỏ chữ Hán, ô kẻ và bảng trượt.
- Font chữ phấn EMS Delight theo giấy phép mở, tải riêng vì thư viện không kèm sẵn.

### 7.3. Học gì từ `ai-historical-video`

Tham khảo tại `ai-historical-video/working-space/tools`.

| Ý tưởng | Ở bên đó | Dùng cho lesson |
|---|---|---|
| Kế hoạch hình tách khỏi trang vẽ | `chapters.json` sinh ra `data.json`, `page.html` chỉ đọc và vẽ | Một trang dùng chung cho mọi lesson. Mỗi ID chỉ có file dữ liệu |
| Bộ hình có sẵn | `render/ink.py`: người, nhà, tài liệu, đồng hồ, trục thời gian, mũi tên | Bộ hình phấn cho tiếng Anh: hộp (in), mặt bàn (on), dấu ghim (at), phố, xe buýt, trục thời gian cho các thì |
| Nét vẽ khớp từng từ | `align/` tạo `words.json`, nét vẽ bắt đầu ngay trước từ khoá | Chữ **on** hiện đúng lúc Narron nói "on" |
| Xem ảnh tĩnh trước | `build_part.py --stills` | Duyệt 6–8 ảnh rồi mới render |
| Render từng đoạn | `video-parts/seg_NN` rồi ghép | Sửa một điểm không phải render lại cả bài |
| Tiếng bút nhỏ dưới giọng | `mix_part.py`, `SFX_LEVEL = 0.385` | Bắt đầu từ mức này, vì bên đó từng để to hơn và bị át giọng |
| Giữ hình ở cuối | `TAIL = 0.8` giây | Nét cuối không bị cắt giữa chừng |
| Mật độ hình | Có hình trong 3–4 giây đầu; không quá khoảng 5 giây trống | Giữ, nhưng để yên hình trong 3 giây người xem trả lời |
| Hình thiếu thì báo | Không vẽ tạm riêng cho một chương | Bổ sung vào bộ hình chung |

Không lấy: cách đặt video dọc vào giữa khung ngang, phần ảnh bằng chứng, và hệ thống chạy tự động trên server.

### 7.4. Một bộ hình, hai khung

Ý tưởng ban đầu là vẽ khung ngang rồi cho người xem TikTok xoay máy. Không nên làm bản chính như vậy:

- Trong bảng tin, video 16:9 chỉ chiếm khoảng một phần ba chiều cao màn hình 9:16. Chữ trên bảng sẽ rất nhỏ.
- TikTok có nút "Full screen" cho video ngang, nhưng người xem phải tự bấm rồi xoay máy ([TechCrunch](https://techcrunch.com/2022/12/13/tiktok-inches-further-youtubes-territory-horizontal-full-screen-mode)). Theo [Kapwing](https://kapwing.com/resources/horizontal-tiktoks), video phải là 16:9 và dài hơn một phút. Chưa thấy tài liệu chính thức của TikTok xác nhận hai điều kiện này.
- Xoay sẵn hình 90 độ trong khung dọc còn tệ hơn: người lướt qua thấy chữ nằm ngang.

**Cách làm:** chia bài thành các **khối**, mỗi khối là một ý gồm từ khoá, hình và câu ví dụ. Mỗi khối vẽ một lần. Khung dọc và khung ngang chỉ khác vị trí đặt khối.

| | Khung dọc 1080×1920, bản chính | Khung ngang 1920×1080 |
|---|---|---|
| Khi giảng | Một khối đầy bề ngang | Một khối ở giữa, hoặc hai khối cạnh nhau khi so sánh |
| Khi tổng kết | Ba khối xếp dọc | Ba khối xếp ngang |
| Lời, thời gian, nét vẽ | Giống nhau | Giống nhau |

![Thử cùng một bộ hình trên hai khung](lesson-bo-cuc-thu.jpg)

Ảnh trên là bản thử thật, xuất từ cùng một bộ khối bằng động cơ vẽ của Chalkboard, mới là ảnh tĩnh. Ảnh chụp lúc chữ đã viết xong; trong video, chữ được viết dần theo lời (mục 7.5). Narron trong ảnh sẽ bỏ. Hai điều phải chỉnh:

- Câu ví dụ phải ngắt hai dòng. Để một dòng thì tràn khung dọc hoặc phải thu chữ quá nhỏ.
- Khung dọc phải chừa vùng tên kênh và mô tả. Renderer podcast đang kết thúc phụ đề ở y = 1480; dùng lại mốc này.

Phần tốn thêm cho khung thứ hai là thời gian máy render và một lần xem ảnh tĩnh, không phải vẽ lại.

### 7.5. Nói tới đâu, viết tới đó

Bảng bắt đầu trống. Người xem thấy bài hình thành cùng lời giảng, thay vì đọc trước rồi nghe lại.

| Lúc | Trên bảng |
|---|---|
| Narron đọc câu ví dụ | Từng từ được viết khi từ đó được nói |
| Narron nhắc tới một vật | Hình bắt đầu vẽ đúng lúc gọi tên |
| Narron nói từ đang học | Từ đó viết bằng phấn màu |
| Narron nói câu sai | Viết câu sai, lau từ sai, rồi viết từ đúng vào cùng chỗ khi Narron sửa |
| Câu hỏi | Viết câu có chỗ trống. Bảng đứng yên 3 giây. Đáp án chỉ được viết khi Narron nói |
| Tổng kết | Các khối đã viết trở lại cạnh nhau. Đây là lúc duy nhất chữ có sẵn |

Quy tắc để giữ được nhịp này:

- **Không viết mọi lời Narron nói.** Phấn chậm hơn miệng. Bảng chỉ có từ khoá, câu ví dụ và hình; lời giải thích chỉ nói.
- Câu ví dụ đọc chậm, để phấn theo kịp. Nếu vẫn không kịp thì cho lời nghỉ lâu hơn hoặc rút ngắn câu, không viết nhanh đến mức mất cảm giác viết tay.
- Khi bảng đang viết đúng câu Narron nói, ẩn phụ đề của câu đó. Hiện cả hai là lặp chữ và lộ câu trước khi phấn viết xong. Phụ đề chỉ hiện ở những lời không có trên bảng.
- Kịch bản ghi rõ mỗi câu thì bảng làm gì, nên cột "Màn hình" ở mục 10 phải viết thành từng thao tác: viết, vẽ, lau, để trống.

Động cơ Chalkboard làm được việc này: mỗi nét phấn có thời điểm bắt đầu và kết thúc riêng. Phần phải làm thêm là lấy thời điểm từng từ từ audio (mục 7.6).

### 7.6. Các bước dựng một lesson

```text
{ID}-lesson.txt -> audio -> thời điểm từng từ -> kế hoạch hình -> ảnh tĩnh để duyệt
                                              -> render từng đoạn, hai khung -> trộn tiếng -> hai file mp4
                -> phụ đề .srt tiếng Anh
```

Những phần phải làm:

1. Trang vẽ và bộ hình dùng chung.
2. Lưu thời điểm từng từ. `align_cues.py` đã lấy được từ Whisper nhưng hiện chỉ lưu theo câu.
3. Cách ghi khoảng lặng 3 giây trong kịch bản, để `render_dialogue.py` chèn đúng chỗ.
4. Xuất `.srt`. Thư viện có `core/render/srt.py`, nhưng cần đổi tên trường của `cues.json` từ `start`, `end` sang `t0`, `t1`.

Audio lesson nên dùng cùng engine với podcast của ID đó để giọng Narron không đổi. Với Voicebox, lesson không tốn phí.

## 8. Lộ trình

Các bước, điểm duyệt và tiến độ nằm ở [lesson-plan-thuc-hien.md](lesson-plan-thuc-hien.md).

Làm một lesson bằng tay trước khi sửa skill, vì chưa biết trang vẽ và khung bài có ổn không. Sửa bốn skill theo một mẫu chưa thử thì dễ phải sửa lại hết.

**Khi nào dừng hoặc đổi cách làm:** sau các cặp đầu, nếu gần như không ai đi từ lesson sang podcast và lesson cũng không kéo được người xem mới.

## 9. Việc còn chờ quyết

Không còn. Hai việc cuối đã chốt ngày 2026-12-23: một bộ hình cho hai khung với khung dọc là bản chính, và giữ tên `narron-episode`, `review-narron-episode`.

## 10. Ví dụ: kịch bản nháp A1-05

Khoảng 415 từ, chưa phải bản cuối.

| Lời Narron | Màn hình |
|---|---|
| In the kitchen. On the desk. At school. Three small words, and they are easy to mix up. | in / on / at |
| Hi, I'm Narron. In this short lesson, you will learn how to choose. | Tên bài, `A1` |
| Here is the big idea. In is for inside. On is for a surface, or a street. At is for a point, or a place where we do something. | Hộp, mặt bàn, dấu ghim |
| Let's start with in. Look at this sentence. I am in the kitchen. | I am **in** the kitchen. |
| The kitchen is a space. I am inside it. So we say in. | Người trong hộp |
| A city is a bigger space, and it works the same way. They live in Helsinki. | They live **in** Helsinki. |
| Be careful here. We don't say, they live on Helsinki. A city is not a surface. We are inside it. | ~~on Helsinki~~ → **in** Helsinki |
| Now, on. The books are on the desk. | The books are **on** the desk. |
| The desk has a top. The books touch it. So we say on. | Sách trên mặt bàn |
| We also use on with the name of a street. Our shop is on the High Street. | Our shop is **on** the High Street. |
| Think of the street as a long line. The shop is somewhere on that line. | Cửa hàng trên một đường kẻ |
| There is one more on. He's on the bus now. For a bus, we say on, even when he is sitting inside. | He's **on** the bus now. |
| The last word is at. The children are at school. | The children are **at** school. |
| Here, we are not thinking about the walls or the rooms. School is the place where they learn. At tells us that place. | Dấu ghim ở trường |
| It is the same with work. I'm at work. | I'm **at** work. |
| And we say, come and sit at the table. You sit in a chair, and the table is in front of you. You are not on top of it. | Come and sit **at** the table. |
| Now it's your turn. I'll say a sentence with one word missing. You say the word. | Your turn |
| Number one. They live, blank, Helsinki. | They live ___ Helsinki. *(lặng 3 giây)* |
| In. They live in Helsinki. It's a city, so we are inside it. | **in** |
| Number two. The books are, blank, the desk. | The books are ___ the desk. *(lặng 3 giây)* |
| On. The books are on the desk. They touch the top. | **on** |
| Number three. The children are, blank, school. | The children are ___ school. *(lặng 3 giây)* |
| At. The children are at school. It's the place where they learn. | **at** |
| So, in for inside. On for a surface or a street. At for a point, or a place where we do something. | Ba hình cạnh nhau |
| Now hear these words in real life. In our podcast, Linnea is helping her mum find her shop. Her mum has the directions on paper, but one small word is wrong. | Ảnh tập podcast |
| Listen for that word. Is it in, on, or at? Can you fix it? | Which word is wrong? |
| The podcast is next. See you there. | Liên kết sang podcast |

Trong podcast, Linnea đọc *"The hotel is in the left"* rồi sửa thành *on the left*. Lesson giao người xem nghe chỗ đó và không nói trước đáp án.
