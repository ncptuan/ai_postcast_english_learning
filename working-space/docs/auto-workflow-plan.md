# Plan: workflow tự động cho Narron

Lập ngày 2026-12-24. Trạng thái: **đã chốt hướng, chưa triển khai gì**.
Mẫu tham khảo: `ai-historical-video/.github` và `working-space/tools/auto`, `tools/ci` của repo đó.

## 1. Đích đến

Mỗi tuần, GitHub Actions tự lấy một ID kế tiếp (ví dụ A2-03) và làm cả podcast lẫn lesson, từ đặc tả tới 4 video và gói đăng. Bạn chỉ duyệt bằng cách merge Pull Request, rồi tự đăng video. Workflow không đăng gì lên YouTube, TikTok hay Facebook.

## 2. Luồng: 2 lần duyệt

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
| 9 | `.git` nặng 1,9 GB vì mp4 cũ | Runner chỉ tải commit mới nhất (`fetch-depth: 1`). Chưa cần dọn lịch sử |

## 5. Tạo giọng ở đâu

Thử cách A trước. Không đạt thì dùng cách B.

### Cách A. Server tự tạo giọng

Chạy thẳng Kokoro và Chatterbox Turbo trên runner Linux, không cần app Voicebox. Mẫu giọng clone của Narron đã có trong repo (`profile-narron.voicebox.zip`). Chưa biết tốc độ khi không có GPU. Đạt khi thoả cả ba:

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
- **Phút chạy GitHub:** repo mẫu là public nên miễn phí; repo này **private** nên có hạn mức. Theo một nguồn thứ ba, gói Free có 12 USD mỗi tháng và runner Linux giá 0,006 USD/phút, tức khoảng 2.000 phút. Cần xem trang Billing để chắc.
- **Thời gian render:** trên Mac, lesson mất khoảng 95–100 giây mỗi khung. Repo mẫu đo Linux chậm hơn Mac 8,8 lần, nhưng đó là renderer khác. Phải đo lại.
- **Đề xuất:** giữ private, đo một tập thật rồi mới xét. Chuyển public sẽ lộ toàn bộ kịch bản, mẫu giọng clone và lịch sử git.

## 7. Các bước làm

Mỗi bước xong mới sang bước sau.

### Bước 0. Giữ an toàn dữ liệu và thử phần rủi ro
- [x] Tạo bucket R2 riêng cho Narron (`ai-podcast-english-learning`). Khoá trên máy ở `~/.config/ai-podcast-english-learning/r2.env`; công cụ là `working-space/tools/ci/r2.sh`.
- [x] Khoá riêng cho bucket này: đã thử ghi, đọc, xoá được, và không vào được bucket của kênh kia (2026-12-24).
- Quyết định 2026-12-24: **không tải media của 20 ID cũ lên R2**, giữ ở máy. R2 chỉ chứa file do workflow tạo cho ID mới. Trên máy có 947 file, khoảng 1,9 GB, khớp giữa hai thư mục sao lưu.
- [x] Viết engine giọng chạy không cần app Voicebox (`render_dialogue.py --engine local`), cùng model và cùng mẫu giọng Narron. Thử 6 câu trên Mac, chỉ dùng CPU, giới hạn 2 luồng: khoảng 1 giây xử lý cho 1 giây tiếng, chưa tính lúc nạp model.
- [x] Sửa renderer podcast cho Linux (font Liberation Sans, Pillow cài riêng), viết `tools/ci/setup-env.sh` và workflow tạm `env-test.yml`. **Chưa chạy trên runner.**
- [ ] Thử giọng cách A trên runner: một lesson, rồi một podcast. Không đạt thì chuyển sang cách B, không kéo dài việc thử.
- [ ] Render thử một podcast và một lesson trên runner, so ảnh với bản Mac.
- [ ] Lấy mốc từ trên runner, so với `words.json` cũ.

- [x] **Thử lại 3 skill listener review** (viết lại ngày 2026-12-23) trên 3 kịch bản cũ, lấy bản trước khi review từ git. Làm trên bản sao, không đụng tập đã thu. Chạy Sonnet 5.6 medium.
  - Đạt khi: cả 3 bài lên 8 trong tối đa 3 vòng, và một lượt nghe mới, không biết các lần chấm trước, không thấy lỗi Gãy nào.
  - Không đạt: xem lỗi còn lại thuộc loại nào rồi sửa đúng skill đó, trước khi viết workflow giai đoạn 1. Lỗi gãy chuyện lặp lại thì sửa từ `narron-episode`, vì sửa từng câu không cứu được cốt truyện.

**Bạn duyệt:** nghe giọng, chọn A hay B; xem kết quả thử 3 skill.

### Bước 1. Khung chạy, chưa gọi Claude
- [ ] Chép và sửa các công cụ ở mục 3 vào `working-space/tools/auto/` và `tools/ci/`.
- [ ] Viết `select_episode.py`, cấu hình thứ tự khoá học, và `preflight`.
- [ ] Sửa `render_video.py` để chạy được trên Linux.
- [ ] Thêm quy tắc chạy không giám sát vào `AGENTS.md`, tạo `CLAUDE.md`.
- [ ] Nếu dùng cách B: viết lệnh tạo và đẩy giọng cho Mac, và mục kiểm "đã có audio" trên PR 1.
- [ ] Chạy giả cả hai giai đoạn, gồm lỗi giả và chạy tiếp.

**Đạt khi:** chạy giả mở được PR, và bộ test cũ vẫn xanh.

### Bước 2. Giai đoạn 1 thật
- [ ] Chạy A2-03, dừng sau từng bước ở lần đầu.
- [ ] Ghi lượt, thời gian và mức dùng gói của mỗi bước.
- [ ] Thử một vòng `owner-review.md`.

**Bạn duyệt:** merge PR kịch bản A2-03 (cách B: sau khi đã đẩy giọng lên).

### Bước 3. Giai đoạn 2 thật
- [ ] Chạy tiếp A2-03: audio, hình, gói đăng, render, PR.
- [ ] Thử sửa một câu audio và một chỗ trên bảng qua `owner-review.md`.
- [ ] Workflow nhỏ điền link sau khi bạn đăng (`narron-thumbnail`, phần điền link).

**Bạn duyệt:** merge PR video A2-03.

### Bước 4. Bật lịch
- [ ] Chạy tay thêm một ID nữa, không cần sửa code giữa chừng.
- [ ] Bật lịch 02:00 thứ 3 giờ Việt Nam (`cron: "0 19 * * 1"`, giờ UTC) bằng biến `AUTO_CRON=1`. Còn PR chưa merge thì lượt đó bỏ qua, không mở ID mới.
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
| 2 | Tạo giọng | Thử trên server trước. Không được thì bạn tạo trên Mac sau khi duyệt kịch bản và đẩy lên nhánh của PR 1 |
| 3 | Mỗi lượt | Cả podcast và lesson |
| 4 | Thứ tự khoá học | Hết A2 rồi mới tới NS. NS-07 trở đi chạy tay khi cần |
| 5 | Lịch chạy | 02:00 thứ 3 giờ Việt Nam. Repo mẫu chạy 02:00 thứ 2, cách nhau 24 giờ |
| 6 | Repo | Giữ private, đo rồi xét |
| 7 | Cổng 8 điểm | `recheck` đạt 8, thêm một lượt nghe mới rồi sửa và chấm lại lần cuối |

## Nguồn cho các con số bên ngoài

- Giá và hạn mức GitHub Actions: [GitHub Docs](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [bài tổng hợp trên dev.to](https://dev.to/kalemi/github-actions-pricing-changes-in-2026-4g0j) (nguồn thứ ba)
- Voicebox trên Linux: [README của Voicebox](https://raw.githubusercontent.com/jamiepine/voicebox/main/README.md)
- Chatterbox Turbo: [trang model](https://huggingface.co/ResembleAI/chatterbox-turbo). Không tìm thấy số đo tốc độ trên CPU
- Số đo của repo mẫu: `ai-historical-video/working-space/docs/auto_workflow_planning/planning.md`
