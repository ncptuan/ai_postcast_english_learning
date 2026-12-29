# Hẹn giờ stage 1 bằng Cloudflare

Lập ngày 2026-12-29. Trạng thái: **đã chạy thử trên Cloudflare, chưa chuyển sang bản thật**. Các bước cài ở mục 5.

## 1. Vì sao cần

GitHub chạy lịch rất muộn. Cấu hình của mình không sai.

| Repo | Giờ đặt (Việt Nam) | Giờ chạy thật | Muộn |
|---|---|---|---|
| `ai_postcast_english_learning` | 00:17 thứ 3, 29/12/2026 | 08:06 | 7 giờ 49 phút |
| `ai-historical-video` | 00:17 thứ 2, 28/12/2026 | 05:42 | 5 giờ 25 phút |

[Tài liệu GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) ghi rõ lịch có thể bị trễ hoặc bị bỏ khi quá tải. Mình cần stage 1 xong trong đêm, nên chuyển phần hẹn giờ sang nơi khác.

## 2. Cách làm

Chỉ thay phần hẹn giờ. GitHub vẫn chạy stage 1 và stage 2 như cũ.

```
Cloudflare, đêm thứ 2 rạng sáng thứ 3 (giờ Việt Nam)
  00:17  chưa có lượt stage 1 nào  → gọi GitHub chạy stage 1
  00:32  vẫn chưa có lượt nào      → gọi lại lần nữa
  00:47  vẫn chưa có lượt nào      → gọi lại lần cuối
```

Lệnh gọi giống như bạn tự bấm "Run workflow" với ô `dry_run` tắt và ô ID để trống. Stage 1 tự lấy hàng "Chưa" kế tiếp. Còn PR chưa merge thì stage 1 tự dừng, như trước.

## 3. Các quyết định

| Việc | Quyết định | Lý do |
|---|---|---|
| Nơi hẹn giờ | Cloudflare Workers, gói miễn phí | Đã có tài khoản vì dùng R2. Chỉ tốn 1 trong 5 lịch miễn phí |
| Lịch | `17,32,47 17 * * MON`, giờ UTC | Ở Cloudflare số `1` là Chủ nhật, khác GitHub. Viết `MON` để không nhầm ngày |
| Tránh chạy hai lần | Trước khi gọi, xem từ đầu giờ đó đã có lượt chạy tay nào trên `main` chưa | Lượt bạn tự bấm trong giờ đó, kể cả chạy thử, cũng được tính |
| Lượt chạy bị lỗi | Không tự chạy lại | Chạy lại tốn hạn mức Claude. Bạn xem lỗi trong GitHub → Actions |
| Báo tin | Không gửi tin. Sáng thứ 3 xem GitHub → Actions | Đã thử ntfy ngày 29/12: bị từ chối (429), vì ntfy giới hạn theo IP mà worker dùng chung IP với người khác |
| Lịch cũ trong GitHub | Bỏ, cùng biến `AUTO_CRON` | Nếu lịch cũ bỗng chạy lại thì sẽ có hai lượt |

## 4. File và khoá

```
working-space/tools/timer/
  README.md          cách dùng hàng ngày, chỗ khó, cách sửa lỗi
  worker.js          gọi GitHub, kiểm tra lại
  wrangler.jsonc     lịch và tên repo
  test_worker.mjs    test, không gọi mạng
```

| Khoá | Để làm gì | Lưu ở đâu |
|---|---|---|
| `GITHUB_TOKEN` | Xem và bấm chạy workflow | Secret của Cloudflare |

Repo này công khai, nên **không ghi khoá vào file nào, và không gửi vào chat**. Worker không có địa chỉ web, nên người ngoài không gọi được.

## 5. Cài đặt

Làm một lần. **Mỗi lần mở Terminal mới, vào thư mục này trước**, nếu không wrangler báo `Could not detect a directory containing static files`:

```
cd ~/Documents/Work/github/ai_postcast_english_learning/working-space/tools/timer
```

1. **Tạo khoá GitHub.** Vào GitHub → Settings → Developer settings → Fine-grained tokens → Generate new token.
   - Repository access: chỉ chọn `ai_postcast_english_learning`.
   - Permissions → Repository → **Actions: Read and write**. Không thêm quyền nào khác, trừ Metadata mà GitHub tự thêm.
   - Ghi ngày hết hạn vào lịch của bạn.
2. **Đăng nhập Cloudflare:** `npx wrangler login`
   - Tài khoản chưa dùng Workers bao giờ: mở [dash.cloudflare.com](https://dash.cloudflare.com) → **Workers & Pages** một lần để Cloudflare tạo tên miền `workers.dev`. Thiếu bước này thì deploy báo lỗi `10063` và lịch không được lưu.
3. **Đưa bản chạy thử lên.** Thay `3` bằng giờ UTC sắp tới (giờ Việt Nam trừ 7). Chừa ít nhất 15 phút trước phút 17, vì Cloudflare cần tới 15 phút để nhận lịch mới.

   ```
   npx wrangler deploy --var DRY_RUN:1 --triggers "17,32,47 3 * * *"
   ```
4. **Nạp khoá.** Lệnh sẽ hỏi giá trị, dán vào đó:

   ```
   npx wrangler secret put GITHUB_TOKEN
   ```
5. **Chờ và xem.** Phút 17 phải có một lượt stage 1 chạy thử, không dùng Claude. Phút 32 và 47 không có thêm lượt nào.
6. **Dọn lượt thử.** Lượt thử mở một PR `[CHẠY THỬ]` chứa nội dung giả. **Đóng PR đó, đừng merge**, rồi xoá nhánh `dryrun/…`. Còn PR này thì lượt thật sẽ tự dừng.
7. **Đưa bản thật lên:** `npx wrangler deploy`. Lệnh này trả về lịch thứ 3 và tắt chạy thử.
8. **Push thay đổi trong repo**, gồm việc bỏ lịch cũ ở `stage-1-content.yml`. Sau đó xoá biến `AUTO_CRON` trên GitHub.

Đừng để bản chạy thử qua đêm: nó chạy mỗi ngày cho tới khi làm bước 7.

## 6. Dùng hàng ngày

| Muốn | Làm |
|---|---|
| Tạm dừng | Đổi `crons` trong `wrangler.jsonc` thành `[]`, rồi `npx wrangler deploy` |
| Đổi giờ | Sửa `crons`, rồi deploy. Giữ ba phút trong cùng một giờ |
| Xem nhật ký | Cloudflare → Workers → `narron-timer` → Logs |
| Đổi khoá GitHub sắp hết hạn | Tạo khoá mới, chạy lại `npx wrangler secret put GITHUB_TOKEN` |

Lỗi và cách sửa: xem [README của narron-timer](../tools/timer/README.md).

## 7. Giới hạn

- Cloudflare cũng có thể gặp sự cố. Vì vậy có ba mốc giờ.
- Đã chạy thử với khoá thật ngày 29/12/2026: gọi đúng 10:17, mốc 10:32 không gọi lần hai.

Nguồn: [Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/), [giới hạn của Workers](https://developers.cloudflare.com/workers/platform/limits/), [API chạy workflow của GitHub](https://docs.github.com/en/rest/actions/workflows).
