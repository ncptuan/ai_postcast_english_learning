---
id: SPEC-nguon-kich-ban
companions: []
sources:
  - ../../story-2026-11-15.md
  - ../../../working_space/rules/narron-podcast.md
  - ../../../working_space/rules/program-framework.md
  - ../../../working_space/rules/narron.md
---

> **Hợp đồng gốc.** SPEC này và các file trong `companions:` là hợp đồng đã kiểm tra bảo toàn, dùng để dựng, thử và đối chiếu. File trong `sources:` chỉ để truy vết. Chỉ mở lại khi cần lý do kể hoặc câu chữ mà hợp đồng này cố ý bỏ. `story-2026-11-15.md` còn chữ sàn 50% và khung 5–15 phút. SPEC này thắng những chữ đó.

# Nguồn kịch bản tập Narron

## Why

Đây là nguồn inject khi dựng kịch bản: một khung cố định để mọi tập Narron cùng một nhịp. Người nghe trên toàn cầu, từ A1 đến C2, đến vì muốn học tiếng Anh. Họ ở lại khi chuyện dễ nghe và bài được dạy đủ, đúng bậc ghi trong tiêu đề. Câu chuyện kể tự nhiên. Câu bài xuất hiện vì một việc trong chuyện cần nó. Khung này là cái giữ; chủ đề, khách, accent và bậc thì đổi. Giọng nói lấy từ dòng `Giọng:` của file bài.

## Capabilities

- **CAP-1**
  - **intent:** Người viết dựng một tập tiếng Anh đứng một mình, Narron với một khách, bậc trên tiêu đề khớp bài và từ của tập.
  - **success:** Người đúng bậc hiểu tập khi không xem tập trước. Mọi lời thoại là tiếng Anh. Tiêu đề ghi bậc, và bài cùng từ thuộc đúng bậc đó.
- **CAP-2**
  - **intent:** Trước khi viết, người viết chọn một hàng trong bảng Tập, lấy 2 hoặc 3 từ ở cột chủ đề từ, rồi chọn một chuyện mạch lạc để bài và các từ đó có lý do được nói.
  - **success:** Kịch bản gắn một ID. Đúng 2 hoặc 3 từ mới của hàng đó. Chuyện ở quá khứ, hiện tại, hoặc tương lai theo chủ đề. Mọi phần quan trọng của bài xuất hiện vì một việc trong chuyện cần câu đó. Hướng là một trong ba: khách xin lời khuyên của Narron, Narron học một kinh nghiệm của khách, hoặc khách tâm sự. Tập thường nằm trong 12–15 phút. Trần 22 phút khi chuyện còn việc mới. Không thêm chuyện cho đủ phút.
- **CAP-3**
  - **intent:** Mọi tập đi một nhịp: câu đầu là việc người nghe làm được hôm nay, gắn một việc thật của khách; một chuyện đời mà mỗi mốc thêm một việc mới; gloss từ mới trong nhịp; mỗi phần quan trọng nói 2 đến 4 lần ở các mốc khác nhau thì Narron dừng, gọi tên mẫu trên câu vừa nói, rồi chuyện sang mốc kế; khép chuyện, shadow một lần, một câu mời người nghe nói về việc của mình, rồi Narron kết với khán giả.
  - **success:** Đọc kịch bản chỉ ra đúng thứ tự đó. Mở khoảng 30 giây, không quá 1 phút. Câu đầu không phải chào kênh và không phải giáo án. Chào kênh là một câu sau câu đầu. Không mở bằng câu giật để lửng. Mỗi mốc của khách sau mở đầu có một tên, giờ, đồ vật, hậu quả, hoặc một câu phản ứng mới. Cùng một câu nguyên văn không đọc lại cho đủ số. Lần dừng không liệt kê các câu khách vừa nói. Shadow chính là lúc Narron đặt câu. Không có lời báo thứ hai. Trước các câu, Narron nói một lần với khách và người nghe rằng hai người sắp nói những câu này cùng nhau, và mời cả hai nói cùng. Lời mời không bắt buộc. Một cách nói, tên khách theo tập: "Hana, Listener, we are going to say these lines together. Say them with me if you want." Rồi Narron nói đúng các câu đó. Khách và người nghe nói theo hoặc không. Sau shadow, Narron mời người nghe nói một việc của chính họ, cùng dạng với chuyện, không bắt buộc. Rồi Narron báo bài học đã hết, kêu gọi subscribe YouTube hoặc like video, mời follow Facebook và TikTok hoặc donate, không đọc URL, nói một câu động lực, hẹn tập sau và chào tạm biệt.
- **CAP-4**
  - **intent:** Narron dạy chính xác trước, và trong các cách đúng chọn cách dễ nhất mà người đúng bậc vẫn nghe ra.
  - **success:** Không có câu giải thích dễ mà sai. Không đọc định nghĩa học thuật. Chỗ đã phải nói phức tạp thì được nói trọn. Từ quanh bài nằm trong bậc trên tiêu đề, không có từ IELTS đưa vào để khoe.
- **CAP-5**
  - **intent:** Từ mới được gloss ngay trong nhịp bởi Narron hoặc khách. Mỗi phần quan trọng được khách nói 2 đến 4 lần, mỗi lần một mốc khác, thì Narron dừng và gọi tên mẫu trên câu vừa nói.
  - **success:** Gloss từ vựng là một mệnh đề tiếng Anh đời thường, nói nghĩa của từ, không gọi người nghe và không dừng. Khách được nói nối một từ và không đứng ra dạy phần quan trọng của bài. 2 đến 4 lần là các mốc chuyện đang cần, không phải một bảng ngôi và không phải đọc lại một câu. Lần dừng không hỏi để liệt kê. Narron gọi tên mẫu trên câu vừa nói, lấy chi tiết của câu đó làm ví dụ, để khách đợi, rồi chuyện sang mốc kế. Câu quay lại trỏ việc khách nói ngay sau đó. Nếu Narron hoặc khách nói lệch, hai người sửa ngay trong chuyện; chỗ đó không thành lần dừng.
- **CAP-6**
  - **intent:** Người nghe nhận ra cùng một chương trình nhờ giọng Narron và nhịp này, dù khách, accent, chủ đề và bậc đổi.
  - **success:** Hai tập khác khách và khác bậc vẫn cùng năm bước của CAP-3 và cùng cách Narron nói ở CAP-4, trừ khi dòng `Giọng:` của file bài khác nhau. Mô tả kênh và mô tả tập điền vào hai mẫu YouTube ở Constraints.

## Constraints

- Narron là host cố định và nói với khán giả trước, rồi với khách như hai người đang ngồi. Mỗi tập một khách. Khách có accent của người đó, kể cả giọng không phải Anh–Mỹ, và một mối liên hệ nói trong một câu. Nhịp, ngắt, cười và đáp lại giống người thật.
- Narron đang sống và làm việc ở Mỹ. Mức được nói là nước Mỹ, chỗ làm, hoặc gần nhà. Narron không chia sẻ thông tin cá nhân và không đưa địa chỉ cá nhân: không số nhà, tên đường, căn hộ, mã bưu điện, số điện thoại, email, hay tên chỗ làm. Nơi ở không thành câu bắt buộc trong lời chào. Narron nói đến khi chuyện cần.
- Tiêu đề ghi bậc. Sổ bài chạy từ A1 đến C2. Người đang ở một bậc chọn tập bậc đó, rồi tập bậc sau khi đã khá hơn. Kênh phát là YouTube. Tập là podcast và video đã thu. Người nghe hỏi bằng comment.
- Trước khi viết, chọn khoá trong `working_space/courses/`, rồi chọn một hàng trong bảng Tập của `planning.md` khoá đó. Trục của hàng là bài của tập. Chất liệu của hàng đi trong lời giải của trục khi chuyện cần, và không thành tập riêng. Hàng Practice không thành tập. Nghe và đọc là tình huống trong cuộc nói. Chuẩn nói của bậc, như hội thoại ngắn hay bài nói đã chuẩn bị, không thành tập riêng. Không viết tập ôn trừ khi hàng mang tên ôn. Khác bậc thì không gộp. Một chủ đề từ kéo dài nhiều tập; tập này chỉ lấy một lát, đúng 2 hoặc 3 từ.
- Nếu ID đã có file trong `working_space/lesson_plan/`, kịch bản chỉ dạy các dạng file đó đã khóa. Chủ đề do Narron đưa, hoặc do AI nghĩ ra, sau khi hàng đã chọn. Chuyện được vui. Chuyện cũng được buồn. Cách kể không bị khóa bởi tỷ lệ câu bài.
- Giọng lấy từ dòng `Giọng:` của file bài. Cách nói của từng giá trị nằm ở `narron-podcast.md`. Thiếu dòng thì coi là `học`.
- Mở đầu, câu đầu là việc người nghe làm được hôm nay, gắn một việc thật đang xảy ra với khách. Rồi một câu chào kênh. Narron nói khách là ai, mối liên hệ một câu, và chủ đề. Phần giải nghĩa đầy đủ để ở lần dừng. Khách chào lại. Mở khoảng 30 giây, không quá 1 phút. Không nới mở đầu. Không mở bằng câu giật để lửng. Mẫu chào kênh, đứng sau câu đầu: "Welcome back to Narron podcast. This is a podcast for learning English."
- Từ vựng thì dễ. Narron hoặc khách nói nối nghĩa của từ ngay trong câu, rồi kể tiếp. Không gọi người nghe. Không dừng. Mẫu: "I'm planning to explore Canada. Explore, you know, walk around a new place and get to know it."
- Một nội dung là một phần quan trọng của bài hôm đó, lấy từ file lesson của tập. Khách nói nội dung đó 2 đến 4 lần. Mỗi lần là một mốc khác: có tên, giờ, đồ vật, hậu quả, hoặc một câu phản ứng mới. Narron dừng một lần cho nội dung đó. Narron gọi tên mẫu trên câu vừa nói và lấy chi tiết của câu đó làm ví dụ. Narron không liệt kê các câu khách vừa nói. Khách đợi. Trong lời giải, Narron có thể nói chỗ người nghe ở bậc đó hay lẫn. "Hay lẫn" là chỗ người nghe hay hiểu nhầm, không phải chỗ Narron hay khách đang nói sai. Xong, Narron quay lại bằng một câu chỉ đúng chỗ chuyện đang tới, rồi khách nói tiếp. Câu quay lại, một cách nói: "Where were we?" hoặc "Okay, we were at the part where you bought the new shirt." Câu đó trỏ việc khách nói ngay sau, không trỏ một đồ vật câu kế đã rời. Việc kế là mẹ thì câu quay lại là mẹ.
- 2 đến 4 lần là số lần khách nói nội dung đó vì các mốc đang kể cần câu đó, không phải số ô trong bảng của bài phải đọc cho đủ, và không phải số lần đọc lại một câu. Khách không đi lần lượt từng người để chưng đủ ngôi. "You're not French." rồi "He's not French." rồi "She's not French." là bảng, dù từng câu đều đúng. Một nhóm người là một câu. Một người có mặt trong chuyện được một câu khi việc của người đó cần câu đó. Ngôi hoặc dạng mà chuyện không tới thì để ngoài. Mốc không thêm việc mới là chuyện nhàm.
- Giấy tờ, form, hoặc một danh sách câu hỏi nằm trong chuyện: Narron đọc và hỏi, khách trả lời. Khách không đọc một câu hỏi rồi tự trả lời trong cùng một hơi. Sau đó khách được hỏi lại Narron, từng câu, và đợi Narron trả lời. Những câu khách hỏi vẫn tính vào 2 đến 4 lần của nội dung câu hỏi.
- Một câu không ai nói trong việc đang kể, chỉ để lấp một ô, là hỏng. Đời là lý do câu được nói. Không có sàn tỷ lệ câu bài. Không cắt chuyện để nâng tỷ lệ.
- Người đang ngồi nói không đọc thao tác của chính mình. Quyết định, lý do, cảm giác, hoặc kết quả thì được nói. Việc người kia đã thấy, hoặc người nghe đã biết từ câu trước, thì không báo cáo. Một chuỗi kiểu "I look. I find. I read. I stand." là hỏng, kể cả khi từng câu đúng ngữ pháp. Tập cũ có chuỗi đó không thành mẫu cho tập sau.
- Chỉ dẫn cách nói không nằm trong câu thoại. Khẽ, chậm, cười, thì thầm, và cụm "in a soft voice", "slowly", "quietly" thuộc tag trong ngoặc, như `[quiet]`. Phần sau tag là điều người đó nói với người kia. Một lý do nói với người kia thì được, như giữ giọng nhỏ vì trẻ đang ngủ. Mô tả cách thu thì không. Một cụm như vậy là hỏng, kể cả khi ngữ pháp đúng. Đây là lỗi riêng. Quy tắc chuỗi thao tác không thay cho lỗi này. Tập cũ có cụm đó không thành mẫu.
- Ví dụ cách cắt một phần lớn, không phải danh sách việc được dừng: một thì có thể thành ba nội dung, câu khẳng định, câu phủ định, rồi câu hỏi. Nghĩa và lúc dùng của thì nằm ở lần khẳng định. Lần phủ định chỉ giải thích phủ định. Lần câu hỏi chỉ giải thích câu hỏi. Narron không dừng để giải thích lại nội dung đã giải thích. Số lần dừng bằng số phần quan trọng của tập.
- Narron nói đúng khi chào, khi nghe, khi đáp, khi gloss và khi dạy. Giọng rõ. Narron được nói tắt nếu người đúng bậc vẫn nghe ra. Lời chỉ phức tạp hơn khi cách dễ không còn chính xác; lúc đó Narron giải thích cho trọn.
- Khi file thoại có tag cảm xúc, `[clear]` khoảng 3 đến 4 lần trong cả tập. Một lần ở câu mở nói việc người nghe làm được hôm nay. Mỗi lần dừng chỉ một câu `[clear]`, đúng câu chỉ chỗ người nghe hay lẫn. Câu gọi người nghe và phần giải thích còn lại dùng tag khác. Cả lần dừng gắn `[clear]` làm Narron nghe như máy. Lời kết với khán giả không dùng `[clear]`.
- Chuyện phải còn mạch lạc. Lời giải không bị cắt thành câu sai và không bị nói qua loa. Chuyện không kể chuyện thứ hai và không đưa mục file lesson ghi là để ngoài.
- Tập thường nằm trong 12–15 phút. Trần 22 phút khi chuyện còn việc mới để kể. Không thêm chuyện cho đủ 12, 15 hay 22 phút. Bài không dạy hết trong 22 phút thì tách tập, không nhồi. Không kéo tới 30 phút.
- Thứ tự cuối tập: chào khép chuyện, shadow, một câu về việc của người nghe, rồi lời kết với khán giả. Narron chào để khép chuyện. Khách vẫn còn đó đến hết lời chào tạm biệt. Shadow chính là lúc Narron đặt câu. Không có lời báo thứ hai. Mỗi lần shadow, trước các câu đó, Narron nói một lần với khách và người nghe. Lời đó cho cả hai hiểu Narron và khách sắp nói những câu này cùng nhau, và mời cả hai nói cùng. Lời mời không bắt buộc, và luôn đứng trước các câu, không đứng sau. Lời không cố định. Ý thì cố định. Một cách nói cho bậc thấp, tên khách theo tập: "Hana, Listener, we are going to say these lines together. Say them with me if you want." Từ "shadow" chỉ dùng khi người đúng bậc nghe ra. Rồi Narron nói đúng các câu đó. Khách và người nghe nói theo hoặc không. Câu để shadow là câu Narron vừa nói, nên người nghe yên tâm là mình đúng.
- Sau shadow, Narron mời người nghe nói một việc của chính họ, cùng dạng với chuyện vừa kể. Một cách nói: "Listener, say one line about your own life, the same kind of thing we just talked about, if you want." Lời mời không bắt buộc và không mở một bài mới. Rồi Narron nói với khán giả bốn ý. Narron báo bài học hôm nay đã kết thúc. Một cách nói: "That's the end of today's lesson." Narron mời follow trang Facebook và trang TikTok, và nói người nghe có thể donate. Cả ba link nằm trong mô tả tập. Narron không đọc URL. Cùng ý đó, Narron kêu gọi subscribe kênh YouTube hoặc like video này. Cả hai được nói mỗi tập. Người nghe làm một trong hai, hoặc không. Nút nằm trên video đang xem, nên việc này không thêm link. Một cách nói: "Subscribe on YouTube or like this video, and follow us on Facebook or TikTok, or donate. The links are in the description." Narron nói đúng một câu truyền động lực cho người học. Lời câu đó không cố định, đổi theo tập, và không mở một bài mới. Narron hẹn gặp ở tập sau và chào tạm biệt. Một cách nói: "See you in the next episode. Bye." Mỗi ý một hoặc hai câu, trừ câu động lực là đúng một câu. Narron không gloss bốn ý này và không mở lần dừng cho chúng.
- Cảm xúc của tập: câu đầu cho người nghe biết mình làm được gì hôm nay, trong một việc thật; lần Narron dạy là chỗ được khai sáng, bám câu vừa nói; đỉnh là lời giải trúng chỗ người nghe hay lẫn; kết là muốn nói một câu về việc của mình, rồi nói theo. Sau shadow và câu về việc của người nghe, người nghe biết bài đã hết, được mời subscribe hoặc like, theo dõi hoặc ủng hộ, nghe một câu động lực, và được chào tạm biệt.
- Mô tả kênh: "Narron talks with one guest about real life, in clear English. The title shows the level. Each episode teaches one lesson and two or three new words, then you can say the new sentences with them."
- Mô tả một tập: "[B1] Narron and [guest] talk about [topic]. This episode teaches [lesson] and the words [word], [word], and [word]. Say one line about your own life if you want, then say the last sentences with us. Follow on Facebook: [link]. Follow on TikTok: [link]. Donate: [link]."

## Non-goals

- Không soạn lại `curriculum.md`, bảng Tập, hay đặc tả học thuật từng ID.
- Không dựng giọng, nhạc nền, hậu kỳ, hay pipeline render.
- Không phát trực tiếp và không bắt người nghe shadow. Không bắt khách hay người nghe nói theo lúc shadow. Không báo shadow hai lần. Không đọc URL trong lời kết. Không biến lời kết thành bài mới. Không bắt follow, subscribe, like hay donate. Không bắt người nghe nói câu về việc của mình.
- Không mở tập bằng câu giật để lửng.
- Không đặt sàn tỷ lệ câu bài. Không cắt chuyện để nâng tỷ lệ. Không thêm chuyện cho đủ phút. Không kéo tập tới 30 phút.
- Không biến cuộc nói thành bài giảng. Lời giảng nằm ở mỗi lần dừng, trên câu vừa nói. Giữa các lần đó, hai người vẫn đang nói chuyện. Không giảng lại cùng một nội dung. Không thêm lần dừng chỉ để lặp câu. Không đọc bảng ngôi, bảng rút gọn, hay hết ví dụ trong file lesson. Không liệt kê lại các câu khách vừa nói. Không gắn `[clear]` cho cả lần dừng.
- Không để người đang nói đọc thao tác của chính mình. Quyết định, lý do, cảm giác và kết quả thì được nói. Chuỗi "I look. I find. I read." không thành lời thoại, và tập cũ có chuỗi đó không thành mẫu.
- Không để chỉ dẫn cách nói lọt vào câu thoại. "in a soft voice", "slowly", "quietly" nằm ở tag. Câu thoại là điều người đó nói với người kia. Quy tắc chuỗi thao tác không thay cho lỗi này.

## Success signal

Inject SPEC này cùng một hàng trong bảng Tập, và file lesson plan của ID đó nếu có. Kịch bản đạt khi một người đọc chỉ ra được bậc khớp tiêu đề, một trong ba hướng chuyện, câu đầu là việc người nghe làm được hôm nay, mỗi mốc của khách có một việc mới, mọi phần quan trọng của bài xuất hiện 2 đến 4 lần ở các mốc khác nhau, mỗi lần dừng gọi tên mẫu trên câu vừa nói và không liệt kê, không có câu dễ-mà-sai, và cuối có một câu mời người nghe nói về việc của mình rồi bốn ý lời kết. Giọng khớp dòng `Giọng:` của file bài. Khách không đọc bảng ngôi và không tự hỏi rồi tự trả lời trên một tờ giấy. Không có chuỗi nhân vật tự kể thao tác của mình. Không có chỉ dẫn cách nói trong câu thoại. Tập thường 12–15 phút, không quá 22, và không có chuyện thêm chỉ để chạm mốc. Nếu file thoại có tag, `[clear]` khoảng 3 đến 4 lần cả tập. Một tập sau, khác khách và khác bậc, vẫn nhận ra cùng nhịp.

## Assumptions

- "Một bài" trong bản kể là trục của hàng bảng Tập. Chất liệu đi trong lời giải của trục đó.
- Việc chương trình chưa có tập hoàn chỉnh, mới có một đoạn thoại mẫu rất ngắn, là trạng thái sản xuất. Nó không thành rule cho các tập sau.

## Open Questions

- `planning.md` vẫn ghi mỗi tập nằm thoải mái trong 8–15 phút. Hợp đồng kịch bản đã khóa tập thường 12–15 phút, trần 22 phút. Sổ bài chưa sửa trong lần này.
- Số lần dừng: hợp đồng kịch bản dừng một lần cho mỗi phần quan trọng, sau 2 đến 4 lần khách nói phần đó ở các mốc khác nhau. `planning.md` vẫn ghi một lần dừng chính cho trục. Sổ bài chưa sửa trong lần này.
- Kịch bản có bắt buộc chỉ dẫn cảm xúc trong ngoặc, kiểu `Narron: [warmly] ...` như `working_space/dialogue/episodes/episode.example.txt`, hay chỉ cần lời thoại nghe như hai người thật? Khi file đã có tag, số lần `[clear]` không còn mở: khoảng 3 đến 4 lần cả tập, theo Constraints.
