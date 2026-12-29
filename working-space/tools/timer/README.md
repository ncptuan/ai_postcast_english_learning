# narron-timer: hẹn giờ chạy stage 1

Mỗi rạng sáng thứ 3, Cloudflare gọi GitHub chạy stage 1, rồi nhắn kết quả vào điện thoại của bạn. Máy Mac tắt vẫn chạy.

Lý do dùng Cloudflare và cách cài từ đầu: [hen-gio-cloudflare.md](../../docs/hen-gio-cloudflare.md).

## Nó làm gì

| Giờ Việt Nam, thứ 3 | Việc | Chữ trong nhật ký |
|---|---|---|
| 00:17 | Chưa có lượt stage 1 nào thì gọi GitHub chạy | `started` |
| 00:32 | Có lượt rồi thì thôi, chưa có thì gọi lại | `already-running` hoặc `started` |
| 00:47 | Không gọi nữa, chỉ nhắn tin | `reported` |

Thức dậy ba lần, nhưng bình thường stage 1 chỉ chạy **một lần**. Giữa các lần đó worker ngủ, không tốn gì.

**Hàng tuần bạn chỉ cần xem điện thoại:**

- **"Stage 1 đã chạy" kèm link:** hẹn giờ tốt. Tin này chỉ nói lượt chạy đã bắt đầu; làm xong hay lỗi thì mở link xem.
- **"Stage 1 KHÔNG chạy" kèm lý do:** xem mục "Khi có lỗi".
- **Không có tin nào:** chính phần hẹn giờ bị hỏng. Xem mục "Khi có lỗi".

Còn PR nội dung chưa merge thì stage 1 vẫn được gọi, nhưng tự dừng và không làm tập mới.

## Các lệnh

Luôn vào thư mục này trước:

```
cd ~/Documents/Work/github/ai_postcast_english_learning/working-space/tools/timer
```

| Muốn | Lệnh |
|---|---|
| Đưa bản thật lên | `npx wrangler deploy` |
| Đưa bản chạy thử lên | `npx wrangler deploy --var DRY_RUN:1 --triggers "17,32,47 3 * * *"` |
| Xem nhật ký trực tiếp | `npx wrangler tail` (thoát: Ctrl + C) |
| Thay khoá GitHub | `npx wrangler secret put GITHUB_TOKEN` |
| Thay địa chỉ nhận tin | `npx wrangler secret put ALERT_URL` |
| Đăng nhập lại Cloudflare | `npx wrangler login` |
| Chạy test, không gọi mạng | `node --test test_worker.mjs` |

## Những chỗ dễ nhầm

### Đọc dòng lịch

```
17,32,47   17   *   *   MON
  phút    giờ  ngày tháng thứ
```

- `*` nghĩa là "bất kỳ". Ở đây giờ là `17`, nên chỉ chạy trong giờ đó, không phải mỗi tiếng.
- **Giờ là giờ UTC.** Giờ Việt Nam = UTC + 7. 17:17 thứ 2 ở UTC là 00:17 **thứ 3** ở Việt Nam, vì vậy lịch ghi `MON`.
- **Viết `MON`, đừng viết số.** Ở Cloudflare `1` là Chủ nhật, còn ở GitHub `1` là thứ 2.

### Bản thật và bản thử

Cloudflare chỉ giữ **một** bản, bản deploy sau đè lên bản trước.

| | Bản thật | Bản thử |
|---|---|---|
| Nằm ở đâu | File `wrangler.jsonc` | Chỉ là phần gõ thêm trong lệnh |
| Lịch | Thứ 3, 00:17 | **Mỗi ngày**, theo giờ bạn gõ (`3` là 10 giờ sáng) |
| `DRY_RUN` | `0`: gọi Claude, tốn hạn mức | `1`: dữ liệu giả, không tốn |

Thử xong phải làm hai việc:

1. Chạy `npx wrangler deploy` để về bản thật. Quên thì ngày nào nó cũng chạy thử, và thứ 3 không có tập mới.
2. **Đóng** PR `[CHẠY THỬ]` trên GitHub, đừng merge, rồi xoá nhánh `dryrun/…`. Còn PR này thì lượt thật sẽ tự dừng.

### `deploy` làm gì

- Lấy `worker.js` và `wrangler.jsonc` trên máy, đưa lên Cloudflare, đè lên bản đang chạy. Hai khoá Secret vẫn còn.
- **Không** chạy stage 1 ngay. Lịch mới có thể mất tới 15 phút mới có hiệu lực.
- Không liên quan đến git. Push lên GitHub không cập nhật Cloudflare, sửa file mà chưa deploy thì Cloudflare vẫn chạy bản cũ.

### Dòng lệnh và trang web

Trang web Cloudflare cũng sửa được: Workers & Pages → `narron-timer` → Settings. Nhưng lần deploy sau sẽ lấy theo file và xoá những gì bạn sửa trên đó. Vì vậy **sửa trong file rồi deploy**, còn trang web thì dùng để xem.

Nếu vẫn sửa lịch trên trang web, chọn tab **Cron expression**. Tab "Schedule" chỉ đặt được một mốc giờ, sẽ thiếu lần gọi lại và tin nhắn.

### Khoá

| Tên | Là gì |
|---|---|
| `GITHUB_TOKEN` | Khoá GitHub, chỉ cho repo này, chỉ quyền Actions: Read and write |
| `ALERT_URL` | Địa chỉ nhận tin, dạng `https://ntfy.sh/<tên chủ đề>` |

Repo này công khai. **Không ghi hai giá trị này vào file nào, không gửi vào chat, che đi khi chụp màn hình.** Khoá GitHub có thể có ngày hết hạn, nên ghi ngày đó vào lịch của bạn.

## Đổi cài đặt

Sửa `wrangler.jsonc`, rồi `npx wrangler deploy`.

- **Tạm dừng:** đổi thành `"crons": []`. Muốn chạy lại thì trả dòng cũ. Đừng xoá hẳn dòng `crons`, vì khi đó lịch cũ vẫn còn.
- **Đổi ngày hoặc giờ:** giữ ba mốc phút trong **cùng một giờ**, và chỉ mốc cuối từ phút 45 trở đi. Worker coi mốc từ phút 45 là mốc nhắn tin, không gọi chạy. Đổi xong, sửa cả lịch trong test cuối của `test_worker.mjs`.

## Kiểm tra nó còn sống

Trên trang web Cloudflare, vào `narron-timer`:

- **Settings → Trigger events:** ô "Next" là lần chạy kế tiếp, giờ UTC. Bản thật phải là một ngày **Mon**, 17:17.
- **Settings → Variables and secrets:** `DRY_RUN` là `0`, và có đủ hai khoá.
- **Observability:** nhật ký từng lần chạy.

Trên GitHub, lượt chạy hiện "Manually run by" tên bạn, dù bạn không bấm. Đó là vì Cloudflare dùng khoá của bạn.

## Khi có lỗi

| Thấy | Nguyên nhân | Cách sửa |
|---|---|---|
| `Could not detect a directory containing static files` | Đứng sai thư mục | Chạy lệnh `cd` ở trên |
| `You need a workers.dev subdomain` (10063) | Tài khoản chưa mở Workers lần nào | Mở Workers & Pages trên trang web một lần, rồi deploy lại |
| `GitHub trả lỗi 401` | Khoá GitHub sai hoặc hết hạn | Tạo khoá mới, `npx wrangler secret put GITHUB_TOKEN` |
| `GitHub trả lỗi 403` hoặc `404` | Khoá thiếu quyền Actions, hoặc chưa chọn repo này | Sửa quyền của khoá trên GitHub |
| `GitHub trả lỗi 422` | Ô `dry_run` trong `stage-1-content.yml` bị đổi tên hoặc bị xoá | Sửa `inputs` trong `worker.js` cho khớp |
| `đã gọi nhưng GitHub không tạo lượt chạy nào` | GitHub đang trục trặc | Xem [githubstatus.com](https://www.githubstatus.com), rồi chạy tay |
| `Không gửi được tin` | `ALERT_URL` sai, hoặc ntfy trục trặc | `npx wrangler secret put ALERT_URL` |
| Không có tin nào | Lịch bị xoá, `ALERT_URL` sai, hoặc Cloudflare trục trặc | Xem Trigger events và Observability |

**Chạy tay khi cần tập ngay:** GitHub → Actions → `stage-1-content` → Run workflow, **bỏ tick `dry_run`**.

## Các file

| File | Để làm gì |
|---|---|
| `worker.js` | Code. `tick` là phần chính, chạy mỗi lần worker thức dậy |
| `wrangler.jsonc` | Tên worker, lịch, repo và workflow cần gọi |
| `test_worker.mjs` | Test. Chạy sau khi sửa `worker.js` hoặc lịch |
