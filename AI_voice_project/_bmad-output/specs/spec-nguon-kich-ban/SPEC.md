---
id: SPEC-nguon-kich-ban
companions: []
sources:
  - ../../story-2026-11-15.md
  - ../../../working_space/rules/narron-podcast.md
  - ../../../working_space/rules/program-framework.md
  - ../../../working_space/rules/narron.md
---

> **Hợp đồng gốc.** SPEC này và các file trong `companions:` là hợp đồng đã kiểm tra bảo toàn, dùng để dựng, thử và đối chiếu. File trong `sources:` chỉ để truy vết. Chỉ mở lại khi cần lý do kể hoặc câu chữ mà hợp đồng này cố ý bỏ.

# Nguồn kịch bản tập Narron

## Why

Đây là nguồn inject khi dựng kịch bản: một khung cố định để mọi tập Narron cùng một nhịp. Người nghe trên toàn cầu, từ A1 đến C2, đến vì muốn học tiếng Anh. Họ ở lại khi tập dễ nghe, dễ hiểu, và dạy đúng việc của bậc ghi trong tiêu đề. Câu chuyện, khách và chủ đề làm cuộc nói giống hai người đang ngồi với nhau. Khung này là cái giữ; chủ đề, khách, accent và bậc thì đổi.

## Capabilities

- **CAP-1**
  - **intent:** Người viết dựng một tập tiếng Anh đứng một mình, Narron với một khách, bậc trên tiêu đề khớp bài và từ của tập.
  - **success:** Người đúng bậc hiểu tập khi không xem tập trước. Mọi lời thoại là tiếng Anh. Tiêu đề ghi bậc, và bài cùng từ thuộc đúng bậc đó.
- **CAP-2**
  - **intent:** Trước khi viết, người viết chọn một hàng trong bảng Tập, lấy 2 hoặc 3 từ ở cột chủ đề từ, rồi chọn một chuyện mạch lạc để bài và các từ đó có lý do được nói.
  - **success:** Kịch bản gắn một ID. Đúng 2 hoặc 3 từ mới của hàng đó. Chuyện ở quá khứ, hiện tại, hoặc tương lai theo chủ đề. Hướng là một trong ba: khách xin lời khuyên của Narron, Narron học một kinh nghiệm của khách, hoặc khách tâm sự.
- **CAP-3**
  - **intent:** Mọi tập đi một nhịp: lời chào thường, một chuyện đời, gloss từ mới trong nhịp nói, dừng khi việc quan trọng, khép chuyện rồi mời shadow.
  - **success:** Đọc kịch bản chỉ ra đúng thứ tự đó. Mở khoảng 30 giây, không quá 1 phút, và không mở bằng drama hay câu để lửng. Cuối tập Narron đặt câu với đúng các từ mới, nói "Say it with me." rồi "Say it with us if you want." Người nghe nói theo hoặc không.
- **CAP-4**
  - **intent:** Narron dạy chính xác trước, và trong các cách đúng chọn cách dễ nhất mà người đúng bậc vẫn nghe ra.
  - **success:** Không có câu giải thích dễ mà sai. Không đọc định nghĩa học thuật. Chỗ đã phải nói phức tạp thì được nói trọn. Từ quanh bài nằm trong bậc trên tiêu đề, không có từ IELTS đưa vào để khoe.
- **CAP-5**
  - **intent:** Từ mới được gloss ngay trong nhịp bởi Narron hoặc khách; chỉ việc quan trọng mới thành lần Narron dừng để dạy người nghe.
  - **success:** Gloss là một mệnh đề tiếng Anh đời thường, không gọi người nghe và không dừng. Khách được gloss một từ và không dạy thì. Lần dừng có câu gọi người nghe và một câu quay lại đúng chỗ chuyện đang tới. Nếu Narron hoặc khách nói lệch, hai người sửa ngay trong chuyện; chỗ đó không thành lần dừng.
- **CAP-6**
  - **intent:** Người nghe nhận ra cùng một chương trình nhờ giọng Narron và nhịp này, dù khách, accent, chủ đề và bậc đổi.
  - **success:** Hai tập khác khách và khác bậc vẫn cùng năm bước của CAP-3 và cùng cách Narron nói ở CAP-4. Mô tả kênh và mô tả tập điền vào hai mẫu YouTube ở Constraints.

## Constraints

- Narron là host cố định và nói với khán giả trước, rồi với khách như hai người đang ngồi. Mỗi tập một khách. Khách có accent của người đó, kể cả giọng không phải Anh–Mỹ, và một mối liên hệ nói trong một câu. Nhịp, ngắt, cười và đáp lại giống người thật.
- Narron đang sống và làm việc ở Mỹ. Mức được nói là nước Mỹ, chỗ làm, hoặc gần nhà. Narron không chia sẻ thông tin cá nhân và không đưa địa chỉ cá nhân: không số nhà, tên đường, căn hộ, mã bưu điện, số điện thoại, email, hay tên chỗ làm. Nơi ở không thành câu bắt buộc trong lời chào. Narron nói đến khi chuyện cần.
- Tiêu đề ghi bậc. Sổ bài chạy từ A1 đến C2. Người đang ở một bậc chọn tập bậc đó, rồi tập bậc sau khi đã khá hơn. Kênh phát là YouTube. Tập là podcast và video đã thu. Người nghe hỏi bằng comment.
- Trước khi viết, chọn một hàng trong bảng Tập của `working_space/english-learning-path-c2/planning.md`. Trục của hàng là bài của tập. Chất liệu của hàng đi trong lời giải của trục khi chuyện cần, và không thành tập riêng. Hàng Practice không thành tập. Nghe và đọc là tình huống trong cuộc nói. Chuẩn nói của bậc, như hội thoại ngắn hay bài nói đã chuẩn bị, không thành tập riêng. Không viết tập ôn trừ khi hàng mang tên ôn. Khác bậc thì không gộp. Một chủ đề từ kéo dài nhiều tập; tập này chỉ lấy một lát, đúng 2 hoặc 3 từ.
- Nếu ID đã có file trong `working_space/lesson_plan/`, kịch bản chỉ dạy các dạng file đó đã khóa. Chủ đề do Narron đưa, hoặc do AI nghĩ ra, sau khi hàng đã chọn. Chuyện được vui. Chuyện cũng được buồn.
- Mở đầu Narron chào kênh, chào khách, nói khách là ai, mối liên hệ một câu, và chủ đề. Khách chào lại. Mẫu chào kênh: "Welcome back to Narron podcast."
- Việc đơn giản, gồm một từ mới: Narron hoặc khách thêm một mệnh đề ngay trong câu rồi kể tiếp. Mẫu: "I'm planning to explore Canada. Explore, you know, walk around a new place and get to know it."
- Việc quan trọng: Narron dừng, gọi người nghe, giải thích đúng, và có thể nói chỗ người nghe ở bậc đó hay lẫn. "Hay lẫn" là chỗ người nghe hay hiểu nhầm, không phải chỗ Narron hay khách đang nói sai. Hết lời giải, Narron hỏi lại khách đang đến đâu bằng một câu cụ thể, rồi khách nói tiếp. Câu gọi: "Wait. If you're learning this, listen for a second." Câu quay lại: "Where were we?" hoặc "Okay, we were at the part where you bought the new shirt."
- Khi bài là một thì, lời giải thường đi qua câu khẳng định, câu phủ định và câu hỏi. Nghĩa và lúc dùng nằm ở phần khẳng định.
- Narron nói đúng khi chào, khi nghe, khi đáp, khi gloss và khi dạy. Giọng rõ. Narron được nói tắt nếu người đúng bậc vẫn nghe ra. Lời chỉ phức tạp hơn khi cách dễ không còn chính xác; lúc đó Narron giải thích cho trọn.
- Chuyện phải còn mạch lạc. Lời giải không bị cắt thành câu sai và không bị nói qua loa.
- Cuối tập Narron chào để khép chuyện. Khách vẫn còn đó. Câu để shadow là câu Narron vừa đặt, nên người nghe yên tâm là mình nói đúng.
- Cảm xúc của tập: mở là lời giới thiệu thường và tò mò vừa đủ về chuyện; lần Narron dạy là chỗ được khai sáng; đỉnh là lời giải trúng chỗ người nghe hay lẫn; kết là muốn nói theo.
- Mô tả kênh: "Narron talks with one guest about real life, in clear English. The title shows the level. Each episode teaches one lesson and two or three new words, then you can say the new sentences with them."
- Mô tả một tập: "[B1] Narron and [guest] talk about [topic]. This episode teaches [lesson] and the words [word], [word], and [word]. Say the last sentences with us if you want."

## Non-goals

- Không soạn lại `curriculum.md`, bảng Tập, hay đặc tả học thuật từng ID.
- Không dựng giọng, nhạc nền, hậu kỳ, hay pipeline render.
- Không phát trực tiếp và không bắt người nghe shadow.
- Không mở tập bằng drama hoặc câu giật.
- Không biến cuộc nói thành bài giảng. Bài chỉ hiện lúc một từ mới vừa được nói, hoặc lúc Narron dừng vì một việc quan trọng.

## Success signal

Inject SPEC này cùng một hàng trong bảng Tập, và file lesson plan của ID đó nếu có. Kịch bản đạt khi một người đọc chỉ ra được bậc khớp tiêu đề, một trong ba hướng chuyện, 2 hoặc 3 từ được gloss trong nhịp, Narron dừng để dạy đúng trục mà không có câu dễ-mà-sai, rồi hai câu "Say it with me." và "Say it with us if you want." Một tập sau, khác khách và khác bậc, vẫn nhận ra cùng nhịp.

## Assumptions

- "Một bài" trong bản kể là trục của hàng bảng Tập. Chất liệu đi trong lời giải của trục đó.
- Việc chương trình chưa có tập hoàn chỉnh, mới có một đoạn thoại mẫu rất ngắn, là trạng thái sản xuất. Nó không thành rule cho các tập sau.

## Open Questions

- Độ dài: story và ba file rule coi 8–15 phút là trường hợp thuận, tập được dài hơn miễn chuyện còn mạch lạc và lời giải không bị nói qua loa. `planning.md` đòi mỗi tập nằm thoải mái trong 8–15 phút, và hàng sổ quá rộng được chia nhỏ để Narron không nói qua loa. Khi hai bên kéo nhau, bên nào thắng?
- Số lần dừng: `planning.md` có một lần dừng chính cho trục, chất liệu nằm trong lần đó. Story và ba file rule coi khoảng 3–5 lần dừng và khoảng 10–30 giây mỗi lần là ước lượng, không có trần, và còn chỗ khó quan trọng thì Narron dừng thêm. Một tập dừng một lần hay nhiều lần?
- Kịch bản có bắt buộc chỉ dẫn cảm xúc trong ngoặc, kiểu `Narron: [warmly] ...` như `working_space/dialogue/episodes/episode.example.txt`, hay chỉ cần lời thoại nghe như hai người thật?
