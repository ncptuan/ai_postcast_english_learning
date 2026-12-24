# Kế hoạch tổ chức lại thư mục

Ngày lập: 2026-12-24. Trạng thái: **xong giai đoạn 1–5, đang chờ giai đoạn 6** (chưa merge vào `main`) (nhánh `chore/restructure`).
Mẫu tham chiếu: `/Users/tuanngo/Documents/Work/github/ai-historical-video/working-space`.

Mục tiêu: thư mục gọn theo mẫu, không mất file, không làm hỏng skill và render.

## 1. Hiện trạng (khảo sát 2026-12-24)

| Vấn đề | Chi tiết |
|---|---|
| Một tập nằm ở nhiều nơi | `lesson_plan/`, `lesson/`, `dialogue/`, `animation/`, `chanel_management/`, `evaluations/` |
| Tool lẫn với dữ liệu | `animation/` chứa cả code dùng chung (`common`, `chalk`, `narron`, `demo`) và thư mục từng tập |
| Đường dẫn cũ xuất hiện nhiều | Khoảng 265 file nhắc `working_space`, `lesson_plan` hoặc `chanel_management`, gồm cả bản copy skill và tài liệu lịch sử |
| Skill có 3 bản | `skills/`, `.claude/skills/`, `.agents/skills/`. Đã lệch ở vài `.memlog.md` và `review-narron-episode/references/how-to-judge.md` (bản `.agents`) |
| Repo nặng | `.git` khoảng 993 MB, có hơn 30 file mp4 đang được git theo dõi |
| File rác bị theo dõi | `__pycache__/*.pyc` ở nhiều nơi |
| Có thể trùng | `RicksClipsSkill/` có 3 bản (V1.1, "V1.1 2", "V1.1 3"), tổng 166 MB |

### Các chỗ dễ hỏng khi di chuyển

1. `dialogue/.gitignore` đang che `.env`, `voices.json`, `out/`, `voice-samples`. Chuyển file mà không chuyển luật ignore thì **khoá API có thể bị commit**.
2. `lesson/{course}/{ID}/stamps.json` lưu **đường dẫn tương đối + hash**. Chuyển file thì phải đổi key, không thì trạng thái sai.
3. `chalk/render.mjs` và `chalk/thumb.mjs` lấy ID từ **tên thư mục** (`{ID}-lesson`). Audio được tìm ở `../../dialogue/out/`.
4. `animation/{ID}/lesson.json` và `{nhân vật}.mjs` dùng đường dẫn tương đối (`../../dialogue/...`, `../narron/...`, `../../RicksClipsSkill/...`).
5. `common/render_video.py` nạp thư viện từ `animation/demo/pydeps`. **Không được xoá `demo/` trước khi xử lý chỗ này.**
6. `render_thumbnail.mjs`, `draft.py`, `resolve_review.py` tìm gốc project bằng cách dò thư mục `working_space/...`.
7. File bị ignore (audio 557 MB, `.env`, `voices.json`, `node_modules`, `.tools`) không đi theo `git mv`, và `git reset` không đưa chúng về chỗ cũ.

## 2. Cấu trúc đề xuất

```
working-space/
├── channel_planning/
│   ├── courses/{course}/planning.md
│   ├── channel/                      # social_link, youtube setup, tiktok bio
│   ├── idea/
│   └── reference/                    # trainning/
├── episodes/
│   └── scenario/{ID}/
│       ├── spec.md                   # đặc tả bài
│       ├── pair.md  lesson.md  stamps.json
│       ├── podcast/                  # scenario.md, guest_into.md
│       ├── script/                   # {ID}.txt, {ID}-lesson.txt
│       ├── audio/                    # {ID}.mp3, {ID}-lesson.mp3 (ignore)
│       ├── video/{ID}/               # cues, lesson.json, sprites, nhân vật, mp4
│       ├── video/{ID}-lesson/        # board, words, srt, mp4
│       └── reviews/                  # evaluations/
├── publish/
│   ├── media/{ID}/{podcast|lesson}/{youtube,tiktok,facebook}/
│   └── module/channel/               # ảnh kênh
├── rules/
├── docs/
│   └── tracking/                     # lesson-*-tracking.md
└── tools/
    ├── voice/                        # render_dialogue, voicebox, voices*.json, .env
    ├── align/                        # align_words, align_cues, .tools
    ├── render/{podcast,chalk,narron}/
    ├── status/                       # pair_status.py
    └── vendor/ricksclips/
```

Giữ nguyên ở gốc: `skills/`, `.claude/`, `.agents/`, `_bmad/`, `_bmad-output/`, `AGENTS.md`.

### Bảng chuyển

| Cũ (`working_space/`) | Mới (`working-space/`) |
|---|---|
| `lesson_plan/{course}/{ID}.md` | `episodes/scenario/{ID}/spec.md` |
| `lesson_plan/{course}/conversations/{ID}/` | `episodes/scenario/{ID}/podcast/` |
| `lesson/{course}/{ID}/` | `episodes/scenario/{ID}/` |
| `dialogue/episodes/` | `episodes/scenario/{ID}/script/` |
| `dialogue/out/` | `episodes/scenario/{ID}/audio/` (file phụ, file thử: xem trước khi chuyển) |
| `animation/{ID}/`, `animation/{ID}-lesson/` | `episodes/scenario/{ID}/video/...` |
| `evaluations/{ID}/`, `evaluations/self-review/{ID}/` | `episodes/scenario/{ID}/reviews/` |
| `chanel_management/{nền tảng}/{ID}[-lesson]/` | `publish/media/{ID}/{podcast\|lesson}/{nền tảng}/` |
| `courses/` | `channel_planning/courses/` |
| `dialogue/*.py`, `*.json`, `.env` | `tools/voice/` |
| `animation/common/` | `tools/render/podcast/` và `tools/align/` |
| `animation/chalk/`, `animation/narron/` | `tools/render/chalk/`, `tools/render/narron/` |
| `lesson/pair_status.py` | `tools/status/` |
| `RicksClipsSkill/` | `tools/vendor/ricksclips/` |

## 3. Quyết định cần chốt trước khi làm

| # | Câu hỏi | Đề xuất | Chốt |
|---|---|---|---|
| Q1 | Đổi `working_space` thành `working-space` như mẫu? | Có, vì đằng nào cũng sửa mọi đường dẫn | ☑ |
| Q2 | Bỏ tầng `{course}` dưới `episodes/`? | Bỏ. Tiền tố ID (A1, NS…) đã phân biệt; course tra trong `planning.md`. Kiểm không có ID trùng | ☑ |
| Q3 | Sửa luôn tên sai chính tả (`chanel`, `trainning`, `guest_into`)? | `chanel`, `trainning` tự hết khi chuyển. Giữ `guest_into.md` để không sửa thêm | ☑ |
| Q4 | Media có tiếp tục commit không? | Ignore mp4/mp3 như dự án mẫu, lưu ngoài git. **Phải có bản sao lưu trước** | ☑ |
| Q5 | Xoá "V1.1 2" và "V1.1 3"? | So sánh nội dung trước, chỉ xoá khi chắc không có sửa đổi riêng | ☑ |
| Q6 | `test_voice/`, `source/`, `animation/demo/` | Xoá sau khi giữ lại `demo/pydeps` ở chỗ khác | ☑ |

Các giai đoạn dưới viết theo cột đề xuất.

## 4. Các giai đoạn

Mỗi giai đoạn một commit (hoặc vài commit nhỏ). Chưa qua mục "Xong khi" thì chưa làm giai đoạn sau. Không tạo tập mới trong lúc làm giai đoạn 3–5.

### Giai đoạn 0: Chuẩn bị và lấy mốc

- [ ] Chốt Q1–Q6.
- [ ] Commit hết việc đang dở (lúc lập plan còn khoảng 17 thay đổi chưa commit).
- [x] Sao lưu **nguyên thư mục** (gồm file bị ignore) ra ngoài repo.
- [x] Tạo nhánh `chore/restructure`. Ba nhánh `feature/a7-review`, `A8-review`, `A8-review-2`: merge hoặc bỏ.
- [x] Lưu mốc ra ngoài repo: kết quả test, `python3 working_space/lesson/pair_status.py --all`, ảnh `stills` của 1 podcast và 1 lesson, 1 thumbnail.

Mốc test ngày 2026-12-24 (chạy theo từng thư mục, `python3 -m pytest`): 71 test đều đạt. Chạy gộp một lệnh từ gốc thì lỗi import, đây là lỗi có sẵn.

**Xong khi:** có bản sao lưu mở được, có file mốc.

### Giai đoạn 1: Dọn rác, chưa đổi cấu trúc

- [x] Bỏ theo dõi `__pycache__`, `*.pyc`. Thêm `.gitignore` ở gốc.
- [x] Đồng bộ 3 bản skill (lấy `skills/` làm gốc, xem khác biệt trước khi ghi đè).
- [x] Xử lý Q5, Q6 (chuyển `demo/pydeps` và sửa `render_video.py` trước khi xoá `demo/`).
- [x] Theo Q4: thêm luật ignore media, `git rm --cached` (file vẫn còn trên máy). Lưu ý: khi merge hoặc checkout ở máy/bản khác, các file này sẽ bị xoá ở đó. **Kể cả máy này:** merge nhánh vào `main` cũng xoá media khỏi thư mục làm việc, nên sau khi merge phải chép lại từ bản sao lưu.

**Xong khi:** test và `pair_status --all` giống mốc.

### Giai đoạn 2: Gom đường dẫn về một chỗ, vẫn cấu trúc cũ

Đây là bước làm cho việc chuyển sau này an toàn.

- [x] Tạo một module đường dẫn cho Python và một cho JS (ví dụ `paths.py`, `paths.mjs`): nhận ID, trả về spec, script, audio, video, publish, reviews.
- [x] Sửa code dùng module đó: `pair_status.py`, `render_dialogue.py`, `render_episode.mjs`, `chalk/render.mjs`, `chalk/thumb.mjs`, `render_thumbnail.mjs`, và các script trong skill (`lesson_row.py`, `mark_reviewed.py`, `find_lesson.py`, `resolve_review.py`, `draft.py`).
- [x] Skill phải chạy được từ cả `.claude/skills/` và `.agents/skills/`, nên script tìm module từ gốc project, không dựa vào vị trí của chính nó.

**Xong khi:** test đạt, `pair_status --all` giống mốc, `stills` giống mốc.

### Giai đoạn 3: Viết script chuyển và chạy thử

- [x] Viết script đọc bảng chuyển ở mục 2, có 3 chế độ: `--dry-run` (in cũ → mới), chạy thật, `--reverse` (đưa về).
- [x] File được theo dõi dùng `git mv`; file bị ignore dùng `mv`. Không ghi đè: đích đã tồn tại thì dừng.
- [x] Script đổi key trong `stamps.json`, **giữ nguyên hash**. Không `record` lại, vì làm vậy sẽ che mất file đã cũ.
- [x] Đổi đường dẫn trong `lesson.json` và import trong `*.mjs`.
- [x] Đổi module đường dẫn sang cấu trúc mới.
- [x] Chạy thử trên **bản copy** của cả thư mục (không dùng `git worktree`, vì thiếu file bị ignore).

**Xong khi:** `--dry-run` liệt kê đủ mọi file, không file nào "không biết đi đâu"; bản copy qua được mục kiểm ở giai đoạn 6.

### Giai đoạn 4: Chuyển thật

- [x] Trước tiên: viết luật ignore cho vị trí mới (`.env`, `voices.json`, audio, `out/`, `node_modules`, `.tools`).
- [x] Đếm file và dung lượng trước khi chuyển.
- [x] Chạy script cho `tools/`, commit. Rồi chạy cho dữ liệu, commit.
- [x] Đếm lại. `git status` không được hiện `.env`, `voices.json`, audio.
- [x] Commit riêng phần di chuyển, không trộn sửa nội dung, để git nhận ra rename.

### Giai đoạn 5: Sửa đường dẫn trong chữ

- [x] Skill: sửa trong `skills/<nhóm>/<tên>/` rồi copy sang `.claude/skills/` và `.agents/skills/`.
- [x] Fixture trong test của skill, `test_pair_status.py`.
- [x] `AGENTS.md`, `skills/readme.md`, các readme trong tools.
- [x] Ba file `_bmad-output/specs/*/SPEC.md` (gồm cả link `sources` ở đầu file).
- [x] `planning.md` của các course nếu có link file.
- [x] **Không sửa** tài liệu lịch sử (tracking, review cũ, `_bmad-output/planning-artifacts`, `.memlog.md`). Ghi một dòng trong `docs/` rằng đường dẫn cũ theo cấu trúc trước ngày chuyển.

**Xong khi:** `git grep -nE 'working_space|lesson_plan|chanel_management'` chỉ còn ra tài liệu lịch sử.

### Giai đoạn 6: Kiểm tra

- [x] Mọi test đạt (số lượng như mốc).
- [x] `pair_status --all` giống mốc từng dòng.
- [x] `stills` và thumbnail giống mốc.
- [ ] Render audio một file lesson bằng Voicebox (miễn phí), align lại, render `clip` ngắn.
- [ ] Chạy thử các skill trên một ID bằng Sonnet 5.6 medium: đặc tả, viết tập, review, video, thumbnail. Trên nhánh riêng, không giữ kết quả.
- [ ] Mở một phiên Claude mới để chắc skill nạp đúng.

**Xong khi:** đạt hết, merge vào `main`.

### Giai đoạn 7 (tuỳ chọn, làm riêng): Thu nhỏ repo

Xoá media khỏi lịch sử git (`git filter-repo`) phải viết lại lịch sử và push đè, **không hoàn tác được** nếu không có bản sao `git clone --mirror`. Chỉ làm sau khi giai đoạn 1–6 ổn định vài ngày. Có thể thử `git gc` trước vì repo đang toàn object rời.

## 5. Khi hỏng thì quay lại

1. Chạy script `--reverse` (đưa cả file bị ignore về).
2. Bỏ nhánh `chore/restructure`, quay về `main`.
3. Nếu vẫn thiếu file: chép lại từ bản sao lưu ở giai đoạn 0.

## 6. Nhật ký thực hiện

| Ngày | Giai đoạn | Đã làm | Kết quả kiểm tra |
|---|---|---|---|
| 2026-12-24 | 0 | Sao lưu `../ai_postcast_english_learning.backup-2026-12-24`, mốc `../ai_postcast_english_learning.baseline-2026-12-24`, tạo nhánh. Chưa lấy ảnh stills/thumbnail; chưa xử lý 3 nhánh feature | Số file bản sao khớp |
| 2026-12-24 | 1 | Ignore rác; bỏ theo dõi pyc; Q5 (gộp `views_golden`, `faces_png`, `sheets_png` vào V1.1 rồi xoá 2 bản kia); Q6 (`pydeps` sang `animation/common/`); đồng bộ `.memlog.md`. Đưa đoạn riêng của `how-to-judge.md` bản `.agents` vào `skills/` và `.claude/`; Q4 (ignore và bỏ theo dõi media) | `pair_status --all` giống mốc; test `common`, `dialogue`, `lesson`, `narron-video` (chạy từ gốc) đạt |
| 2026-12-24 | 2 | `working_space/tools/narron_paths.py` và `.mjs`; `pair_status`, `render_dialogue`, `chalk/render`, `chalk/thumb` và 5 script skill dùng module. Giai đoạn 3 còn phải đổi: module, `lesson.json`, import `*.mjs`, fixture test | Test đạt; `pair_status --all` giống mốc; stills, thumbnail giống mốc; script cũ và mới ra cùng kết quả |
| 2026-12-24 | 3 | `_migration/restructure.py` (`--apply`, `--reverse`) và `code.patch`. Khác plan: đổi tên file rồi `git add` thay cho `git mv`; self-review vào `reviews/self-review/` (tránh trùng tên); `align_*` và `.tools` sang `tools/align/`; bỏ test "hai lesson cùng ID"; lúc apply xoá `__pycache__`, `.pytest_cache`, `.DS_Store` (reverse không trả lại) | Bản copy: 6843 file chuyển, tracked và ignored khớp; test đạt; `pair_status --all`, stills, thumbnail giống mốc; Voicebox và align chạy được; reverse khớp từng byte. **Chưa:** chạy thử skill, phiên Claude mới |
| 2026-12-24 | 4 | Chạy `restructure.py --apply` trên repo thật; commit riêng phần chuyển (`edce03f`) và phần code (`5467461`). Khác plan: chuyển một lần cho cả `tools/` và dữ liệu. Bản chụp trước khi chuyển: `../ai_postcast_english_learning.before-move-2026-12-24` | 8359 file → 6844 (bỏ 1515 file cache, thêm `tools/align/.gitignore`); `.env`, `voices.json`, audio vẫn được ignore |
| 2026-12-24 | 5 | Sửa đường dẫn trong skill (3 bản), `AGENTS.md`, hai SPEC, readme, rules, comment code, link trong `lesson.md`/`pair.md`, ghi chú đăng bài. Đồng bộ thêm `narron-naturalness` (giai đoạn 1 bỏ sót). Stamp của NS được cập nhật vì `spec.md` chỉ đổi đường dẫn | Test đạt; `pair_status --all`, stills, thumbnail lesson giống mốc; không link tương đối nào gãy trong tài liệu đang dùng |
| 2026-12-24 | Bổ sung | `publish/media/{ID}/{podcast\|lesson}/{long\|short}/` thay cho `youtube/tiktok/facebook` (thay sơ đồ ở mục 2). Video hoàn chỉnh và `.en.srt` chuyển từ `episodes/…/video/` sang `publish/`. `post.md` (Facebook) nằm ở `long/`, `caption.md` và 4 file `short.mp4` ở `short/`. Script: `_migration/publish_long_short.py` | 287 file chuyển; test đạt; `pair_status --all` giống mốc; trên bản copy, render lesson (ngang, dọc, srt), podcast (cả hai) và thumbnail ra đúng `publish/` |

Đường dẫn trong tài liệu lịch sử (`docs/tracking/`, review cũ, `_bmad-output/planning-artifacts`, `.memlog.md`) theo cấu trúc trước ngày 2026-12-24. Bảng chuyển ở mục 2 và `_migration/restructure.py` cho biết file cũ giờ ở đâu.
