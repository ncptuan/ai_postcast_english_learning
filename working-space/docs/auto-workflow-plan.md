# Plan: workflow tự động cho Narron

Lập ngày 2026-12-24. Cập nhật 2026-12-26. Trạng thái: **stage 1 và stage 2 đều đã chạy thật trên GitHub với A2-03. Narron xem video, ghi `self-review.md`; phần chung và nội dung A2-03 đã sửa, chờ stage 2 dựng lại**.
Mẫu tham khảo: `ai-historical-video/.github` và `working-space/tools/auto`, `tools/ci` của repo đó.

## 1. Đích đến

Mỗi tuần, GitHub Actions tự lấy một ID kế tiếp (ví dụ A2-03) và làm cả podcast lẫn lesson, từ đặc tả tới 4 video và gói đăng. Bạn chỉ duyệt bằng cách merge Pull Request, rồi tự đăng video. Workflow không đăng gì lên YouTube, TikTok hay Facebook.

## 2. Luồng: 2 lần duyệt

> **Đổi ngày 2026-12-25.** Stage 1 làm hết phần cần Claude, gồm cả bảng phấn, ngoại hình khách, thumbnail và chữ đăng. Stage 2 chỉ còn giọng, khớp chữ, render, và không gọi Claude. Phần này thắng các mục bên dưới nếu khác nhau.
>
> - Bảng phấn neo theo từ nên làm được trước khi có giọng. `tools/align/estimate_words.py` ước lượng mốc giờ để kiểm bố cục (lệch −8% đến +2% so với 20 lesson đã thu). Stage 2 thay bằng mốc thật và phải kiểm lại bảng.
> - Tiến độ stage 1 nằm ở `auto/stage1.json` trong thư mục của ID, trên nhánh `auto/{ID}-script`, không nằm trên R2. Nhờ vậy stage 1 chỉ cần một khoá là token Claude. R2 cần cho stage 2; stage 1 chỉ dùng để cất nhật ký, không có thì bỏ qua.
> - Mỗi bước xong là push ngay, máy hỏng giữa chừng không mất việc.
> - Không đạt 8 điểm thì dừng trước phần hình và chữ, mở PR `[CHƯA ĐẠT 8]`.

> **Thêm ngày 2026-12-26: chế độ chỉ làm lesson.** Dùng khi podcast đã xong hoặc đã đăng, chỉ lesson cần làm lại.
>
> - **Stage 1:** điền ID, tick ô `only_lesson`. Claude sửa đặc tả, viết lại lesson, vẽ bảng, viết chữ đăng của lesson. Bước nào lỡ sửa podcast thì script trả podcast về nguyên như cũ. Không có phần nghe chấm điểm, vì phần đó dành cho podcast. Nhánh `auto/{ID}-lesson`.
> - **Stage 2:** điền một hoặc nhiều ID (`A1-02 A1-03 A1-04`), ô `side` chọn "chỉ lesson". Các bài dựng song song, mỗi bài một nhánh `auto/{ID}-lesson-video` và một PR riêng. Một bài lỗi thì các bài khác vẫn chạy tiếp. Podcast thì mỗi lượt một ID.
> - Stage 2 không nhận bài có bảng vẽ cho lời cũ: nó báo bảng trỏ vào chữ nào không còn trong kịch bản.
> - Viết trên máy rồi push cũng được: stage 2 chỉ cần kịch bản, bảng, chữ đăng đủ và khớp nhau.

```
Lịch hàng tuần hoặc chạy tay
  → Giai đoạn 1: đặc tả + kịch bản   → PR 1 (bạn đọc kịch bản, merge = duyệt)
     (nếu server không tạo được giọng: bạn tạo giọng trên Mac trước khi merge, xem mục 5)
  → Giai đoạn 2: audio + video + gói đăng → PR 2 (bạn nghe, xem, merge = duyệt)
  → Bạn đăng tay → chạy workflow điền link
```

Repo mẫu có 3 giai đoạn vì phần xuất bản còn phải dựng video dài và ghép short. Ở Narron, renderer đã cho ra đủ video ngang và dọc; phần xuất bản chỉ còn thumbnail và chữ. Gộp vào giai đoạn 2 thì bạn bớt một lần chờ, và xem video cùng tiêu đề, thumbnail một lượt.

### Giai đoạn 1: đặc tả và kịch bản

| Bước | Skill hoặc script | Máy kiểm sau bước |
|---|---|---|
| `spec` | `lesson-academic-spec` | `spec.md` có, hàng planning thành `Rồi` |
| `spec-review` | `correct-lesson-spec` | hàng planning thành `Reviewed` |
| `write` | `narron-episode` (cả hai bên) | `pair_status.py`, đếm từ, định dạng `Tên: [tag] lời` |
| `review` | `review-narron-episode`, rồi sửa theo báo cáo | có kết luận cho podcast, lesson và liên kết |
| `listener-review` | `narron-listener-review` | có `reviews/review.md` |
| `apply-review` | `apply-listener-review` | `pair_status.py` |
| `recheck` | `recheck-listener-review`, chưa đạt thì lặp lại `apply-review` | cổng 8 điểm, xem bên dưới |
| `fresh-listen` | `narron-listener-review` trên bản sao không có review cũ, rồi `apply` và `recheck` một lần | không còn lỗi Gãy, `recheck` vẫn đạt 8 |
| `final-check` | `review-narron-episode` trên bản đã sửa | bài học, độ dài, câu chung với lesson vẫn đúng |

#### Cổng 8 điểm

Đây là chỗ hay kẹt khi chạy tay: A1-05 và NS-03 đều có 3 file chấm, NS-03 dừng ở 7,9.

1. `narron-listener-review` chạy **đúng hai lần**: lần đầu mở vòng lặp, lần hai là lượt nghe mới ở mục 3. Giữa hai lần đó chỉ lặp `apply` → `recheck`, vì mỗi lần nghe lại từ đầu lại mở thêm lỗi ở câu cũ.
2. Lặp tối đa **3 vòng** `apply` → `recheck`. Dừng sớm nếu một vòng không giảm được lỗi nào.
3. **Lượt nghe mới (chốt 2026-12-24).** Khi `recheck` đạt 8, chạy một review đầy đủ trên bản sao đã bỏ hết review và bản nháp cũ, rồi `apply` và `recheck` đúng một lần trên kết quả đó. Không đòi lượt nghe mới đạt 8, và không nghe mới lần thứ ba.
4. **Đạt cổng** khi `recheck` cuối cùng từ 8 điểm và không còn lỗi Gãy. PR ghi điểm của lượt nghe mới, các lỗi Gãy nó tìm ra và cách đã sửa, cùng những lỗi người nghe phụ gọi là Gãy mà người chấm hạ xuống hoặc bỏ, để bạn tự xét.
5. **Script tính điểm, không phải Claude.** Bước chấm ghi số lỗi Gãy và Cứng vào một dòng cố định, script tra bảng điểm của skill. Đạt 8 nghĩa là 0 Gãy và tối đa 3 Cứng.
6. **Không nói với bước chấm rằng "phải đạt 8".** Nói vậy thì nó dễ bỏ qua lỗi để đủ điểm. Yêu cầu đạt 8 nằm ở script.
7. Mỗi bước là một phiên Claude mới, để bước chấm không nhớ lý do của bước sửa.
8. Bước review phải được phép dùng công cụ Agent, vì skill cần một người nghe thứ hai. Thiếu nó, bản sửa còn nhiều lỗi hơn hẳn (theo ghi chép thử của skill).
9. Không đạt cổng (hết 3 vòng, hoặc sau lượt nghe mới): PR vẫn mở với tiêu đề `[CHƯA ĐẠT 8]`, kèm danh sách lỗi còn lại và câu thay đề xuất nếu có. Lỡ merge thì giai đoạn 2 vẫn từ chối chạy. Bạn sửa qua `owner-review.md`, hoặc chạy tay với `force` nếu thấy chấp nhận được.
10. Nếu `final-check` thấy lỗi thì sửa lỗi đó, rồi `recheck` thêm một lần trước khi mở PR.

**Kết quả thử ngày 2026-12-24** (A1-12, NS-03, NS-06, bản trước mọi lần review, Sonnet 5.6 medium, mỗi bài chạy một lần):

| ID | Điểm đầu | Sau 1 vòng sửa | Nghe mới, không biết lần chấm trước | Thời gian review + sửa + chấm lại |
|---|---|---|---|---|
| A1-12 | 6 (2 Gãy, 12 Cứng) | 8 (0 Gãy, 1 Cứng) | 7 (0 Gãy, 13 Cứng) | 4 phút 34 giây |
| NS-03 | 5 (5 Gãy, 23 Cứng) | 8 (0 Gãy, 1 Cứng) | 7 (0 Gãy, 22 Cứng) | 6 phút 24 giây |
| NS-06 | 6 (2 Gãy, 15 Cứng) | 8 (0 Gãy, 0 Cứng) | 7,5 (0 Gãy, 7 Cứng) | 5 phút 31 giây |

- Đạt tiêu chí đã đặt: cả 3 bài lên 8 sau một vòng, lượt nghe mới chấm 0 Gãy. Người nghe phụ trong lượt đó có gọi 3 lỗi là Gãy (A1-12: 1, NS-03: 2), người chấm chính hạ xuống Cứng hoặc bỏ.
- Trong 42 lỗi cứng lượt nghe mới nêu, 22 chỉ nằm ở câu vừa sửa, 14 chỉ ở câu chưa sửa, 6 ở cả hai. Tức là `recheck` chấm câu vừa sửa dễ hơn nhiều so với người nghe mới.

Vì vậy cổng có thêm lượt nghe mới ở mục 3. Phần sửa sau lượt nghe mới chưa được thử; đo ở Bước 2.

**Giới hạn của con số 8:** `recheck` chỉ chấm lỗi đã nêu và câu đã sửa. Lượt nghe mới bắt thêm lỗi, nhưng bản sửa cuối cùng vẫn do `recheck` chấm, nên bạn vẫn cần đọc kịch bản ở PR 1.

### Giai đoạn 2: audio, video, gói đăng

| Job | Việc | Dùng Claude |
|---|---|---|
| `prep` | Chốt giai đoạn 1, kiểm khoá, kiểm hạn mức | Không |
| `audio` (podcast và lesson song song) | Tạo giọng, cho máy nghe lại, so với kịch bản, lấy mốc từng từ | Không |
| `visual` (hai bên song song) | Podcast: nhân vật khách, `lesson.json`, `cues.json`. Lesson: `board.json`, xem ảnh tĩnh, sửa | Có, `narron-video` |
| `pack` | Thumbnail, tiêu đề, mô tả, caption, post | Có, `narron-thumbnail` |
| `render` (4 job: 2 bên × ngang, dọc) | Render video, làm phụ đề lesson | Không |
| `finish` | Kiểm đủ file, thời lượng video khớp audio, mở PR 2 | Không |

Render tách khỏi Claude vì lệnh render chạy lâu và không cần Claude trông.

**Điểm duyệt đang có trong skill.** `narron-video` hiện dừng để bạn nghe audio lesson, rồi dừng lần nữa để bạn xem ảnh tĩnh. Khi server tạo giọng, cả hai dồn về PR 2 (khi bạn tạo giọng trên Mac thì phần nghe nằm ở PR 1, xem mục 5):

- Máy nghe thấy câu đọc sai thì thu lại riêng câu đó, tối đa 3 lần. Vẫn sai thì dừng, không render.
- Tên riêng và "I am" / "I'm" máy không kết luận được. PR 2 liệt kê các từ này kèm mốc giờ để bạn nghe.
- Khi server tạo giọng, dấu "audio đã duyệt" trong `stamps.json` chỉ ghi sau khi bạn merge PR 2.

### Khi bạn chưa ưng

Ghi `owner-review.md` trên nhánh của PR, chia mục theo tên bước, rồi chạy lại. Chỉ bước được nêu và các bước phụ thuộc nó chạy lại; bên không được nhắc thì giữ nguyên. Có thể sửa thẳng file trên nhánh.

## 3. Lấy lại được gì từ repo mẫu

| Phần | Cách dùng |
|---|---|
| `run_step.py`, `status.py`, `owner_review.py`, `r2.sh`, `preflight.sh` | Chép sang, đổi tên khoá, đường dẫn và lời nhắc |
| `stage1.sh`, `stage2.sh`, `stages.json`, các file `.yml` | Giữ khung, viết lại các bước |
| `select_episode.py`, `set_status.py` | Viết lại: bảng planning của Narron có cột khác |
| `s2_tools.sh`, `s3_tools.sh`, phần Vbee và clone lemo | Không dùng: Narron có giọng và renderer riêng, lemo đã nằm trong repo |

Các bài học đã trả giá ở repo mẫu, áp dụng ngay từ đầu:

- Công cụ và skill luôn lấy từ `main` mới nhất, kể cả khi chạy tiếp trên nhánh cũ.
- Script kiểm tra do hệ thống chạy sau mỗi bước, không để Claude tự chạy.
- Hết hạn mức hoặc lỗi đăng nhập thì dừng ngay. Lỗi khác hai lần thì khoá, chờ bạn.
- Mọi bước lưu log và phần làm dở, để chạy tiếp không mất việc.
- Có chế độ chạy thử bằng dữ liệu giả, không gọi Claude.
- Claude không được thấy khoá R2, khoá giọng hay token GitHub.

## 4. Những chỗ Narron khác, phải xử lý trước

| # | Vấn đề | Cách xử lý |
|---|---|---|
| 1 | **Giọng đang chạy bằng app Voicebox trên Mac.** Bản Linux không có file cài sẵn | Xem mục 5. Đây là rủi ro lớn nhất |
| 2 | Podcast render bằng font Arial ở đường dẫn của macOS, và Pillow trong `pydeps/` là bản macOS | Đưa một font dùng chung vào repo; trên Linux cài Pillow bằng pip và bỏ qua `pydeps/` |
| 3 | **mp3 và mp4 không có trong thư mục repo hiện tại.** Bản cũ của 20 ID nằm ở `ai_postcast_english_learning.before-move-2026-12-24` và `.backup-2026-12-24` | Giữ ở máy, không đưa lên R2. Đừng xoá hai thư mục này khi chưa chép media về repo |
| 4 | `pair_status.py` xét file có thật trên ổ đĩa | Runner tải media của ID từ R2 về trước khi hỏi |
| 5 | Bảng planning chỉ có `Chưa` / `Rồi` / `Reviewed`, không cho biết audio hay video tới đâu | Chọn hàng `Chưa` đầu tiên. Tiến độ sau đó nằm ở `status.json` trên R2, không thêm cột mới |
| 6 | Workflow mẫu kiểm mã tập bằng `[A-Z]+-[0-9]+`, sẽ từ chối `A1-05` | Dùng mẫu `ID` trong `narron_paths.py` |
| 7 | Skill bảo hỏi hoặc chờ bạn ở vài chỗ | Thêm mục "Chạy không giám sát" (`AUTO_WORKFLOW=1`) vào `AGENTS.md`, và tạo `CLAUDE.md` trỏ tới nó. Chạy tay thì skill vẫn hỏi như cũ |
| 8 | Cambridge và Oxford từng trả lỗi 403 khi làm đặc tả A2-02 | Không điền theo trí nhớ. Chỗ trống ghi vào `gaps.md` và hiện trong PR 1 |
| 9 | `.git` nặng 1,9 GB vì mp4 cũ | Runner chỉ tải commit mới nhất (`fetch-depth: 1`). Việc dọn lịch sử xem Bước 0b |

## 5. Tạo giọng ở đâu

Thử cách A trước. Không đạt thì dùng cách B.

### Cách A. Server tự tạo giọng

Chạy thẳng Kokoro và Chatterbox Turbo trên runner Linux, không cần app Voicebox. Mẫu giọng clone của Narron đã có trong repo (`profile-narron.voicebox.zip`) và giữ nguyên ở đó. Chưa biết tốc độ khi không có GPU. Đạt khi thoả cả ba:

1. Bạn nghe cạnh bản Voicebox cũ và chấp nhận giọng Narron.
2. Một podcast khoảng 12 phút tạo xong trong một job (dự kiến giới hạn 3 giờ).
3. Máy nghe lại không thấy nhiều câu sai hơn bản Voicebox.

### Cách B. Bạn tạo giọng trên Mac, ngay trong PR kịch bản

1. Giai đoạn 1 viết xong kịch bản và mở PR 1.
2. Bạn đọc kịch bản, sửa nếu cần, tới khi thấy ổn.
3. Trên Mac, mở Voicebox và chạy một lệnh với ID. Lệnh lấy nhánh của PR về, tạo giọng cho podcast và lesson, cho máy nghe lại và liệt kê câu nghi sai.
4. Bạn nghe. Câu nào sai thì thu lại riêng câu đó.
5. Chạy lệnh đẩy lên. Lệnh tải mp3 lên R2, rồi commit và push lên **đúng nhánh của PR 1** một file nhỏ ghi mã băm của mp3 và của kịch bản, cùng dấu "audio đã duyệt".
6. Bạn merge PR 1 = duyệt cả kịch bản và giọng. Giai đoạn 2 tự chạy, bỏ qua bước tạo giọng và lấy mp3 từ R2.

Vì sao mp3 lên R2 mà không vào nhánh git: `.gitignore` đang chặn mp3, và git giữ mọi bản thu cũ mãi mãi (`.git` đã nặng 1,9 GB). Với bạn vẫn chỉ là một lệnh.

Chặn nhầm lẫn:

- PR 1 có mục kiểm "đã có audio". Chưa có thì mục này đỏ.
- Lỡ merge khi chưa có audio thì giai đoạn 2 dừng ngay, không tốn Claude. Bạn đẩy audio lên R2 rồi chạy tay giai đoạn 2.
- Kịch bản bị sửa sau khi thu thì mã băm lệch, mục kiểm đỏ lại và báo cần thu lại.

ElevenLabs để dành cho tập cần đúng accent, vì tính phí theo ký tự.

## 6. Chi phí và giới hạn

- **Claude:** dùng token gói đăng ký như repo mẫu, chạy Sonnet 5.6 mức medium. Repo mẫu ghi nhận một tập tốn khoảng 80% một cửa sổ 5 giờ của gói Pro. Narron chưa đo. Hai kênh dùng chung gói, nên lịch phải khác ngày.
- **Phút chạy GitHub:** repo public dùng runner thường thì miễn phí, không giới hạn phút. Repo private ở gói Free có 12 USD mỗi tháng; với giá 0,006 USD/phút (nguồn thứ ba) là khoảng 2.000 phút.
- **Thời gian render:** trên Mac, lesson mất khoảng 95–100 giây mỗi khung. Repo mẫu đo Linux chậm hơn Mac 8,8 lần, nhưng đó là renderer khác. Phải đo lại.
- **Quyết định 2026-12-25:** chuyển sang public để chạy miễn phí, sau khi xong Bước 0b.

## 7. Các bước làm

Mỗi bước xong mới sang bước sau.

### Bước 0. Giữ an toàn dữ liệu và thử phần rủi ro
- [x] Tạo bucket R2 riêng cho Narron (`ai-podcast-english-learning`). Khoá trên máy ở `~/.config/ai-podcast-english-learning/r2.env`; công cụ là `working-space/tools/ci/r2.sh`.
- [x] Khoá riêng cho bucket này: đã thử ghi, đọc, xoá được, và không vào được bucket của kênh kia (2026-12-24).
- Quyết định 2026-12-24: **không tải media của 20 ID cũ lên R2**, giữ ở máy. R2 chỉ chứa file do workflow tạo cho ID mới. Trên máy có 947 file, khoảng 1,9 GB, khớp giữa hai thư mục sao lưu.
- [x] Viết engine giọng chạy không cần app Voicebox (`render_dialogue.py --engine local`), cùng model và cùng mẫu giọng Narron. Thử 6 câu trên Mac, chỉ dùng CPU, giới hạn 2 luồng: khoảng 1 giây xử lý cho 1 giây tiếng, chưa tính lúc nạp model.
- [x] Sửa renderer podcast cho Linux (font Liberation Sans, Pillow cài riêng), viết `tools/ci/setup-env.sh` và workflow tạm `env-test.yml`.
- [x] Chạy `env-test` lần 1 (2026-12-25, repo private, runner 2 nhân / 7 GB RAM):
  - Lesson A1-05: đạt. Tạo giọng 654 giây cho 206 giây âm thanh, căn từ 51 giây, khớp 449/454 từ.
  - Podcast A1-05: tạo xong cả 133/133 câu trong khoảng 21 phút, rồi máy mất liên lạc ở bước ghép file. Nguyên nhân gần như chắc chắn là hết RAM: ghép 133 file cùng lúc tốn 2,4 GB (đo trên Mac) trong khi model giọng còn trong RAM.
  - Đã sửa `voicebox_engine.py`: chỉnh từng câu rồi mới nối, tốn 0,08 GB, âm thanh ra giống hệt cách cũ.
- [x] Chạy `env-test` lần 2 (2026-12-25): cả 6 job đạt, tổng 1 giờ 6 phút, cộng các job khoảng 129 phút máy.

  | Việc (A1-05) | Lesson, 3 phút 26 giây | Podcast, 10 phút 39 giây |
  |---|---|---|
  | Tạo giọng | 554 giây | 1065 giây |
  | Căn từ | 33 giây, khớp 446/454 | 240 giây, khớp 1765/1772 |
  | Render ngang | 358 giây | 2421 giây |
  | Render dọc | 332 giây | 2231 giây |

  `check_cues` không báo lỗi. Video podcast nặng 367 MB (ngang) và 452 MB (dọc).
- [x] Nghe giọng tạo trên runner: ổn. **Chốt cách A (2026-12-25)**, GitHub tự tạo giọng; cách B chỉ là dự phòng.
- [ ] Render thử một podcast và một lesson trên runner, so ảnh với bản Mac.
- [ ] Lấy mốc từ trên runner, so với `words.json` cũ.

- [x] **Thử lại 3 skill listener review** (viết lại ngày 2026-12-23) trên 3 kịch bản cũ, lấy bản trước khi review từ git. Làm trên bản sao, không đụng tập đã thu. Chạy Sonnet 5.6 medium.
  - Đạt khi: cả 3 bài lên 8 trong tối đa 3 vòng, và một lượt nghe mới, không biết các lần chấm trước, không thấy lỗi Gãy nào.
  - Không đạt: xem lỗi còn lại thuộc loại nào rồi sửa đúng skill đó, trước khi viết workflow giai đoạn 1. Lỗi gãy chuyện lặp lại thì sửa từ `narron-episode`, vì sửa từng câu không cứu được cốt truyện.

**Bạn duyệt:** nghe giọng, chọn A hay B; xem kết quả thử 3 skill.

### Bước 0b. Kiểm tra trước khi public

Repo chỉ được public khi mọi ô "bắt buộc" đã xong. Khoá thật chỉ tạo trong GitHub Secrets sau bước này.

#### 1. Có đang lộ khoá không

Kết quả quét ngày 2026-12-25, gồm toàn bộ lịch sử git trên mọi nhánh và thư mục hiện tại:

- [x] **Không tìm thấy khoá thật nào.** gitleaks báo 10 chỗ, đã xem từng chỗ, đều là báo nhầm: mã băm trong `files-manifest.csv`, tên cache trong `env-test.yml`, mã công khai nằm trong trang web đã tải về.
- [x] So trực tiếp giá trị khoá R2, ElevenLabs và các mã giọng trong `voices.json` trên máy với lịch sử git: không có giá trị nào từng được commit. `.env` chưa từng được commit.
- [x] Quét lại `main` ngày 2026-12-25, trước khi public: 6 chỗ báo nhầm cũ, không có khoá thật.
- [ ] Thêm bước quét gitleaks vào `preflight`, kèm `.gitleaks.toml` bỏ qua các chỗ báo nhầm đã xem.

gitleaks không đọc bên trong ảnh, video và file nén.

#### 2. Thứ không phải khoá nhưng không nên public

| Thứ | Vì sao | Cách xử lý |
|---|---|---|
| Bộ RicksClips, `tools/vendor/ricksclips` (165 MB) | Giấy phép cấm chia sẻ hay công bố file | **Đã chốt 2026-12-25:** bỏ hoàn toàn. Thay bằng cách vẽ ở Bước 0c |
| Mẫu giọng Narron, `profile-narron.voicebox.zip` | Ai tải về cũng nhân bản được giọng của kênh | **Đã chốt 2026-12-25:** chấp nhận, giữ trong repo, không đưa lên R2 |
| Phụ đề của kênh khác, `channel_planning/reference/walk_and_talk` (6 file), và tài liệu tải về trong các thư mục `imports/` (124 file, có 16 PDF) và `docs/NS-06` (2 PDF) | Nội dung của người khác, chưa có quyền đăng lại | **Bắt buộc.** Không đưa vào bản public; giữ ở máy. Ghi chú do mình viết và link nguồn thì giữ |
| Email cá nhân | Nằm trong 168 commit cũ, nhưng đã công khai sẵn ở repo mẫu | Không cần dọn riêng |
| 96 file mp4 cũ trong lịch sử (khoảng 1,7 GB) | Ai cũng tải được, và làm repo nặng | Gỡ khỏi lịch sử (đã chốt) |

Kịch bản, đặc tả, kế hoạch kênh, skill và công cụ **sẽ công khai**, gồm cả tập chưa đăng.

#### 3. Cách public: vẫn repo này, lịch sử sạch

Xoá file ở commit mới không xoá nó khỏi lịch sử, và PR 1 vẫn giữ commit cũ. GitHub Support có thể từ chối gỡ thứ không phải dữ liệu nhạy cảm, nên không trông vào họ.

- [x] Sao lưu nguyên repo ở `ai_postcast_english_learning.before-clean-2026-12-25`, cạnh thư mục này.
- [x] Dọn thử trên bản sao `ai_postcast_english_learning.clean-2026-12-25`: gỡ RicksClips, thư mục `imports/`, phụ đề của kênh khác, 2 PDF NS-06, mp4 và `.pyc` khỏi mọi commit của `main`. `.git` từ 1,9 GB còn 196 MB. Không còn đường dẫn nào thuộc các loại đó trong lịch sử.
- [x] Dọn lại từ `main` đã push (26fcfe4) ở `ai_postcast_english_learning.clean2-2026-12-25`, quét khoá và chạy test.
- Đã chốt: làm trên repo hiện tại, **không xoá và không tạo lại repo**.
- [x] Force push bản sạch lên `main` (2026-12-25, `07b18e0` → `d9d4c1f`, vẫn 171 commit). Nhánh `chore/restructure` trên GitHub đã xoá. Bản clone mới từ GitHub chạy test đạt.
- Lịch sử cũ đầy đủ ở nhánh `before-clean-07b18e0` trong `ai_postcast_english_learning.before-clean-2026-12-25`. Không push từ bản đó hay từ nhánh cũ trên máy.
- Còn sót: PR 1 vẫn trỏ tới commit cũ (`f4cd9b0`), trong đó có RicksClips và tài liệu của người khác. Bạn không tự xoá được chỗ này; có thể gửi yêu cầu cho GitHub Support, nhưng họ có thể từ chối.
- [x] Đã chuyển public (2026-12-25).

#### 4. Quyền và cài đặt trên GitHub

Hiện tại: chỉ có `ncptuan` là admin, không có lời mời, deploy key, webhook, secret hay lượt chạy Actions nào.

Trước khi public:

- [x] Xác thực 2 lớp đã bật (bạn xác nhận 2026-12-25).
- [x] Không có người cộng tác nào ngoài `ncptuan`. Người lạ chỉ đọc và fork được.
- [x] Quyền mặc định của token Actions là **chỉ đọc**. Job nào cần ghi thì khai báo riêng trong workflow.
- [x] Đã bật "Allow GitHub Actions to create and approve pull requests".
- [ ] Tắt Issues nếu không dùng; Wiki và Discussions đang tắt sẵn.
- [ ] Không thêm LICENSE, để người khác không được cấp quyền dùng lại nội dung.

Ngay sau khi public (repo private gói Free chưa có các mục này):

- [x] PR từ fork: "Require approval for all external contributors".
- [x] Ruleset `Protect main`: cấm xoá và force push, admin được bỏ qua. Không bắt buộc qua PR, để bạn vẫn push thẳng được.
- [x] Secret scanning và push protection đã bật (2026-12-25). Có 1 cảnh báo: khoá Telegram trong một trang web tải về (`digests/retry/austronesian-doi`). Đây là khoá của kẻ khác, nằm trong mã ăn cắp mật khẩu mà trang đó bị chèn; gitleaks đã bỏ sót. Đã bỏ cả thư mục `digests/retry` (14 file) khỏi repo, giữ ở máy. Commit cũ vẫn còn file này.
- [ ] Sau đó mới tạo `CLAUDE_CODE_OAUTH_TOKEN` và 4 khoá R2 trong Secrets.

#### 5. Luật khi viết workflow cho repo public

- [ ] Không dùng `pull_request_target`. Chỉ chạy tiếp khi PR đã merge **và** nhánh thuộc chính repo này, như repo mẫu.
- [ ] Không đưa nội dung issue, bình luận hay PR của người lạ vào lời nhắc cho Claude. Tên nhánh và tiêu đề PR chỉ truyền qua biến môi trường.
- [ ] Khoá phiên bản action bằng mã commit trong mọi workflow có dùng khoá.
- [ ] **Log và Artifacts của repo public ai cũng xem được.** Log của Claude, mp3, video nháp để trên R2; PR chỉ đưa link tạm có hạn. Không in biến môi trường ra log.
- [ ] Repo public 60 ngày không có hoạt động thì GitHub tắt lịch chạy; `preflight` cần nhắc.

**Bạn duyệt:** danh sách file sẽ public và kết quả quét cuối, rồi mới chuyển public.

### Bước 0c. Thay RicksClips trong video podcast

Podcast hiện chỉ cần hai hình tĩnh cho mỗi người (nghỉ và nói), nên phần phải thay nhỏ.

| Hướng | Giấy phép | Nhận xét |
|---|---|---|
| **Chalkboard của lemo-opuscar** (đề xuất) | Code MIT | Engine đã có trong repo và đang vẽ lesson, thumbnail. Podcast và lesson cùng một bảng phấn |
| Mid-century Toon của lemo-opuscar | Code MIT | Có nhân vật hoạt hình màu, nhưng khác hẳn lesson; phải đưa thêm một engine vào repo |
| Stick-figure của lemo-opuscar | Code MIT | Người que đơn giản, khó phân biệt khách mời |
| `APROChanel/whatif-flat` | MIT | Con rối vẽ bằng canvas cho video dọc. Mới đọc mô tả, chưa thử |

- [x] Vẽ thử Narron và Linnea bằng phấn, khung ngang và dọc: `working-space/docs/podcast-chalk/thu-1.png`. Nhân vật vẽ mới, không dùng code RicksClips.
- [x] Duyệt phong cách phấn (2026-12-25). Phụ đề giữ khung nền tối và chữ thường như cũ, không viết bằng phấn.
- [x] Bản đầu của renderer: `tools/render/podcast/chalk/`, 30 hình/giây, miệng theo độ to của tiếng. Render thử 20 giây A1-05 (ngang 23 giây, dọc 26 giây, chạy cùng lúc trên Mac).
- [x] Duyệt chuyển động (2026-12-25).
- [x] Hoàn thiện renderer `tools/render/podcast/render_video.py`: 14 kiểu tóc, 7 kiểu áo và phụ kiện, kính, râu, khuyên tai, cảnh có người thứ ba. Ngoại hình khách khai báo bằng `look` trong `lesson.json`.
- [x] Khai báo ngoại hình cho khách của cả 20 ID, gồm 9 ID chưa có video podcast.
- [x] Gỡ RicksClips, nhân vật Narron cũ, file vẽ khách cũ và ảnh sinh ra từ chúng khỏi thư mục làm việc. Sửa skill `narron-video`, `AGENTS.md`, `env-test.yml`, `setup-env.sh`.
- [x] Gỡ khỏi lịch sử `main` trên GitHub (Bước 0b).
- Quyết định 2026-12-25: **không render lại video của các ID cũ**, vì đã đăng rồi. Hình mới chỉ dùng cho ID mới, từ A2-03.
- [x] Đo thời gian render trên runner (`env-test`, xem Bước 0).
- [ ] Avatar và banner kênh vẫn là hình Narron cũ; đổi hay không thì bạn quyết.

### Bước 1. Khung chạy, chưa gọi Claude
- [x] Stage 1 ở `working-space/tools/auto/`: `stage1.py` (điều khiển), `run_step.py` (gọi Claude), `steps.json` (việc của từng bước), `checks.py` (máy kiểm), `gate.py` (tính điểm), `select_episode.py`, `fake_claude.py` (chạy thử), `test_auto.py`.
- [x] Workflow `.github/workflows/stage-1-content.yml`. Lịch nằm ở Cloudflare, xem Bước 4.
- [x] Thêm mục "Running unattended" vào `AGENTS.md`, tạo `CLAUDE.md`.
- [x] Chạy giả trên Mac: đạt trọn, không đạt 8, hết hạn mức rồi chạy tiếp, bước hỏng rồi tự sửa, lỗi 2 lần thì khoá, đi tiếp dù dưới 8, `owner-review.md`, push và mở PR (GitHub giả).
- [x] Chạy giả trên GitHub (`dry_run=true`), rồi đóng PR và xoá nhánh `dryrun/A2-03-script`.
- [x] Lỗi gặp trên GitHub mà máy Mac không lộ: thiếu `numpy` (bước `visuals`); thiếu `socat` nên Claude không chạy được lệnh shell nào (bước `spec`, lần chạy thật 1).
- [x] `probe_shell.py`: trước stage 1, chạy Claude Code thật với API giả trên localhost để thử các lệnh skill cần. Không tốn hạn mức, hỏng thì dừng ngay tại đó.
- [x] Stage 2: `.github/workflows/stage-2-video.yml` và `tools/auto/stage2.py`. Không gọi Claude. Cần 4 khoá R2 trong GitHub Secrets.
  - Tự chạy khi PR 1 được merge (khi `auto/stage1.json` trên `main` đổi). PR 1 dở dang thì từ chối.
  - `prep` kiểm nội dung và chọn giọng cho khách mới: giọng Kokoro đúng giới tính, ít dùng nhất. `voice` thu, cho máy nghe lại, thu lại câu Narron đọc sai (tối đa 3 lượt, giữ lượt tốt nhất), căn từ. `render` ra 4 video ở 4 máy. `finish` kiểm khổ hình, độ dài, tiếng rồi mở PR 2.
  - **Đổi 2026-12-25:** khi xong, R2 chỉ giữ 4 video trong `{ID}/`. File trung gian đi qua `_work/` rồi được dọn. Không dùng Artifacts, vì repo public thì ai cũng tải được. Podcast nén ở mức CRF 28 (mức 20 nặng gấp 4 mà nhìn như nhau: A2-03 từng nặng 1 GB). Thiếu hoặc sai khoá thì stage 2 dừng ngay ở bước đầu. Lấy về Mac: `python3 working-space/tools/auto/stage2.py get {ID}`.
  - Câu chưa ưng: chạy tay với ô `redo_podcast` / `redo_lesson`. Giọng Kokoro của khách đọc lại y hệt, muốn khác phải sửa lời.
- [x] Bảng phấn chịu được mốc giờ thật lệch chút ít: nét cuối được vẽ nhanh hơn (tối đa gấp đôi) nếu lệnh xoá tới sớm. Thử 20 lesson với mốc ước lượng: trước khi sửa 1 lesson không mở được, và A1-05 với giọng từ GitHub cũng vậy.
  - **Thêm 2026-12-26:** nhanh gấp đôi vẫn không kịp thì khăn lau chờ, tối đa 0,8 giây. `render.mjs <thư mục lesson> speeds` đọc thử nhanh chậm 8 kiểu; `checks.py` chạy nó ở bước `visuals`, để lỗi này lộ ra trước khi thu giọng. Thử 252 lần trên 21 lesson: không lần nào vỡ bảng.
- [x] Chạy trọn stage 2 trên Mac với A1-05: giọng lấy từ `env-test`, còn lại chạy thật, GitHub giả.
- [x] Xoá `env-test.yml`, stage 2 đã thay nó.
- [ ] Quét gitleaks trong workflow. Hiện dựa vào push protection của GitHub.

### Bước 2. Giai đoạn 1 thật
- [x] Chạy A2-03, dừng sau từng bước ở lần đầu.
- [ ] Ghi lượt, thời gian và mức dùng gói của mỗi bước.
- [ ] Thử một vòng `owner-review.md`.

**Bạn duyệt:** merge PR kịch bản A2-03 (cách B: sau khi đã đẩy giọng lên).

### Bước 3. Giai đoạn 2 thật
- [x] Chạy A2-03 lần đầu: đủ 4 video và PR, nhưng R2 nặng 1 GB (đã sửa ở Bước 1).
- [x] Dựng lại A2-03 sau khi sửa nội dung (2026-12-26, chạy 38 phút, đủ 4 video, PR #6). Narron xem và ưng.
- [x] Review 19 lesson chưa đăng theo chuẩn của A2-03: [lesson-review-2026-12-26.md](lesson-review-2026-12-26.md).
- [x] Vá phần chung theo review đó, thêm chế độ chỉ làm lesson (2026-12-26). Danh sách ở bảng bên dưới.
- [x] Viết lại nội dung 19 lesson trên máy bằng Sonnet 5.6 (2026-12-26). Podcast không đổi chữ nào.
- [ ] Stage 2 thu giọng và dựng 19 lesson đó, mỗi bài một PR.
- [ ] Thử sửa một câu audio và một chỗ trên bảng qua `owner-review.md`.
- [ ] Workflow nhỏ điền link sau khi bạn đăng (`narron-thumbnail`, phần điền link).

**Bạn duyệt:** merge PR video A2-03.

**Sửa theo self-review A2-03 (2026-12-26).** Sửa phần chung trước để các ID sau không lặp lại:

| Narron ghi | Sửa ở đâu | Ai giữ cho khỏi tái diễn |
|---|---|---|
| Phần giảng thiếu: V1 V2 V3, -ed, từ tín hiệu, dùng khi nào | Đặc tả có `## Bản đồ bài giảng` sáu phần; `lesson-academic-spec/references/level-inventory.md` ghi mỗi bậc gồm gì; SPEC lesson: bài đứng một mình, 550–950 từ | `pair_status.py map {ID}`, và `checks.py` ở bước `spec`, `spec-review`, `write` |
| Lesson đi theo podcast quá sát | Skill viết và review: tối đa một phần tư số lượt dùng từ của podcast | `pair_status.py {ID}` |
| Gạch chữ `is` trước khi viết `he is` | `board.js`: gạch, gạch dưới, viết đè chỉ được trỏ vào chữ đã nói | Bảng báo lỗi và dừng ngay; `test_board.mjs` |
| Cuối bài không thấy podcast nào | Lệnh `card` vẽ thẻ `Podcast {ID}` | Bảng không có thẻ thì không render |
| Podcast: ai đang nói với ai, và đồng hồ | Dải trên cùng: `parts` và `clock` trong `lesson.json` | `checks.py` ở bước `visuals` |

Đã thử bằng Sonnet 5.6 medium trên bản copy: đặc tả A2-03, đặc tả A2-04, kịch bản lesson A2-03 đều đủ bản đồ.

**Sửa theo review 19 lesson (2026-12-26).** Cũng sửa phần chung trước:

| Lỗi ở 19 lesson | Sửa ở đâu | Ai giữ cho khỏi tái diễn |
|---|---|---|
| Chữ vừa viết xong đã bị lau | Khăn lau ở đầu câu thì giọng tự nghỉ thêm cho đủ 1 giây (`render.mjs holds`, `--gaps`). Giữa câu thì máy báo lỗi | `render.mjs check`, dòng `wiped too soon`; stage 2 tự thêm khoảng nghỉ |
| Bảng trống trong lúc Narron nói | Máy đo chỗ trống từ 3 giây | `check`, dòng `board empty` |
| Chữ tô màu hoặc đáp án lệch, dính chữ bên cạnh | Chữ viết đè phải giống hệt chữ cũ; ô trống tự rộng theo đáp án | `check`, dòng `chalk on chalk`; `test_board.mjs` |
| Bài NS kể nghiên cứu, không giao việc | SPEC lesson: khung bài NS có phần "ngày mai làm gì", 400–650 từ | `checks.py` ở bước `write` |
| "Your turn" hỏi lại câu vừa nghe | Skill viết và review: câu hỏi phải là câu mới | `pair_status.py {ID}` |
| Lần nào cũng dựng cả podcast đã đăng | Chế độ chỉ làm lesson | `stage1.py --only lesson` trả podcast về như cũ |
| Bảng cũ có thể bị dựng với lời mới | Stage 2 so từng chỗ neo của bảng với kịch bản | `stage2.py prep` |
| Một nét vẽ không bao giờ hiện vì hai bước trùng tên | `board.js` không nhận hai bước cùng tên | Bảng báo lỗi và dừng ngay; `test_board.mjs` |
| Giọng nói một cụm hai lần ("we work, we work") ở đoạn dạy cách ghép câu (A1-02, A1-03, 2026-12-27) | `local_engine.py` đọc riêng từng câu ngắn giống nhau, không đọc một hơi. Máy nghe lại coi mọi cụm nói hai lần là lỗi và thu lại, dù chỉ hai chữ | `test_local_engine.py`, `test_align_words.py`, `test_stage2.py`. PR ghi "đọc lặp" nếu vẫn còn |
| Từ cần tô vàng mà viết hoa thì không vàng | `board.js` hiểu cả chữ hoa, và không nhận từ không có trong câu | Bảng báo lỗi và dừng ngay; `test_board.mjs` |
| Câu dài xuống dòng sai chỗ ("the / supermarket") | Máy ngắt sau dấu câu, sau một cụm trọn nghĩa như `going to`, không để `the`, `and`, `how` đứng cuối dòng | `test_board.mjs` có 20 câu mẫu |
| Hai cột chữ to nhỏ khác nhau | Mọi ô của một bảng hai cột dùng chung một cỡ chữ | `test_board.mjs` |
| Hình không giống vật được nói: cửa hàng như ngôi nhà, đồng hồ 10 giờ 10 cạnh câu "at 8 o'clock" | Vẽ lại cửa hàng, kim đồng hồ, nhà và ô tô; thêm chìa khoá trên bàn, đĩa vừa ăn xong | Skill `narron-video` ghi giờ nào dùng kim nấy |

Người vẽ bảng có thêm hai lệnh: `render.mjs … check` báo mọi lỗi máy thấy được trong vài giây, và `… sheet` chụp mọi bảng đầy của hai khổ để nhìn bằng mắt. Hình có sẵn: `node working-space/tools/render/chalk/figures.mjs <thư mục>`.

### Bước 4. Bật lịch
- [ ] Chạy tay thêm một ID nữa, không cần sửa code giữa chừng.
- [x] Bật lịch 00:17 thứ 3 giờ Việt Nam (`cron: "17 17 * * 1"`, giờ UTC) bằng biến `AUTO_CRON=1`. Đã bật 2026-12-26, lượt đầu là thứ 3 ngày 29/12. **GitHub chạy lượt đó muộn gần 8 tiếng (08:06).** Còn PR chưa merge thì lượt đó bỏ qua, không mở ID mới.
- [ ] Chuyển hẹn giờ sang Cloudflare, vẫn 00:17 thứ 3: code ở `working-space/tools/timer`, cách cài ở [hen-gio-cloudflare.md](hen-gio-cloudflare.md). Bỏ lịch GitHub và `AUTO_CRON`.
- [ ] Sau vài tuần, xem lại chi phí và mức dùng gói.

## 8. File sẽ có

```
.github/workflows/  preflight.yml, stage-1-script.yml, stage-2-video.yml, stage-2-close.yml, fill-links.yml
.github/actions/setup/action.yml
working-space/tools/auto/   run_step.py, status.py, select_episode.py, owner_review.py, stages.json, stage1.sh, stage2.sh, preflight.sh
working-space/tools/ci/     setup-env.sh, r2.sh
Cách B thêm:  .github/workflows/audio-check.yml, working-space/tools/auto/voice_local.sh
working-space/channel_planning/auto-workflow.config.json
CLAUDE.md
```

Khoá cần tạo trong GitHub Secrets: `CLAUDE_CODE_OAUTH_TOKEN` và 4 khoá R2. Thêm `ELEVENLABS_API_KEY` chỉ khi có tập dùng ElevenLabs.

## 9. Đã chốt (2026-12-24)

| # | Việc | Quyết định |
|---|---|---|
| 1 | Số lần duyệt | 2 |
| 2 | Tạo giọng | Cách A: GitHub tự tạo (chốt 2026-12-25, sau khi nghe thử A1-05). Cách B là dự phòng |
| 3 | Mỗi lượt | Cả podcast và lesson |
| 4 | Thứ tự khoá học | Hết A2 rồi mới tới NS. NS-07 trở đi chạy tay khi cần |
| 5 | Lịch chạy | 00:17 thứ 3 giờ Việt Nam. Repo mẫu chạy 02:00 thứ 2, cách nhau 24 giờ |
| 6 | Repo | Public để chạy Actions miễn phí (đổi ngày 2026-12-25), chỉ sau khi xong Bước 0b |
| 7 | Cổng 8 điểm | `recheck` đạt 8, thêm một lượt nghe mới rồi sửa và chấm lại lần cuối |

## Nguồn cho các con số bên ngoài

- Giá và hạn mức GitHub Actions: [GitHub Docs](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [bài tổng hợp trên dev.to](https://dev.to/kalemi/github-actions-pricing-changes-in-2026-4g0j) (nguồn thứ ba)
- Public repo và Actions: [bảng giá 2026](https://resources.github.com/actions/2026-pricing-changes-for-github-actions/), [đổi chế độ hiển thị](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility), [dùng pull_request_target an toàn](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target), [cài đặt Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
- Voicebox trên Linux: [README của Voicebox](https://raw.githubusercontent.com/jamiepine/voicebox/main/README.md)
- Chatterbox Turbo: [trang model](https://huggingface.co/ResembleAI/chatterbox-turbo). Không tìm thấy số đo tốc độ trên CPU
- Số đo của repo mẫu: `ai-historical-video/working-space/docs/auto_workflow_planning/planning.md`
