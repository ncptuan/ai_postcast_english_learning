#!/bin/sh
# Làm việc với kho R2 (Cloudflare) bằng rclone. Dùng chung cho máy bạn và runner GitHub.
#
# Khoá: đọc từ biến môi trường R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET.
#   Trên runner: workflow truyền từ GitHub Secrets.
#   Trên máy: tự nạp file ~/.config/ai-podcast-english-learning/r2.env nếu có (đổi đường dẫn bằng R2_ENV_FILE).
# Không dùng file cấu hình rclone, không in khoá ra màn hình.
#
# Dùng:
#   sh r2.sh check                      thử ghi, đọc lại, xoá một file nhỏ trong _canary/ (không đụng file khác)
#   sh r2.sh ls [tiền_tố]               liệt kê (mặc định cả bucket, theo thư mục)
#   sh r2.sh du [tiền_tố]               dung lượng
#   sh r2.sh push <thư_mục_máy> <tiền_tố>   tải lên (chỉ thêm và cập nhật, KHÔNG xoá gì trên R2)
#   sh r2.sh pull <tiền_tố> <thư_mục_máy>   tải về
#   sh r2.sh get <đường_dẫn_trên_R2> <file_máy>   tải về MỘT file
#   sh r2.sh put <file_máy> <đường_dẫn_trên_R2>   tải lên MỘT file
#   sh r2.sh clean <ID>/<số_lần_chạy>   xoá file trung gian của một lần chạy, CHỈ trong _work/
#   sh r2.sh exists <đường_dẫn_trên_R2>   mã 0 có, 1 không có, 2 lỗi
set -eu

ENV_FILE=${R2_ENV_FILE:-$HOME/.config/ai-podcast-english-learning/r2.env}
if [ -z "${R2_ACCOUNT_ID:-}" ] && [ -f "$ENV_FILE" ]; then set -a; . "$ENV_FILE"; set +a; fi
for v in R2_ACCOUNT_ID R2_ACCESS_KEY_ID R2_SECRET_ACCESS_KEY R2_BUCKET; do
  eval "val=\${$v:-}"
  [ -n "$val" ] || { echo "x  Thiếu biến $v (đặt trong môi trường hoặc trong $ENV_FILE)" >&2; exit 1; }
done
command -v rclone >/dev/null || { echo "x  Chưa có rclone (Mac: brew install rclone)" >&2; exit 1; }

# Cloudflare R2 là S3-compatible. Provider 'Cloudflare' có từ rclone khoảng 1.59 (chưa kiểm chứng chính xác); bản cũ hơn dùng 'Other'.
ver=$(rclone version | head -1 | sed -E 's/[^0-9]*([0-9]+\.[0-9]+).*/\1/')
if [ "$(printf '%s\n1.59\n' "$ver" | sort -t. -k1,1n -k2,2n | head -1)" = "1.59" ]; then PROVIDER=${R2_PROVIDER:-Cloudflare}; else PROVIDER=${R2_PROVIDER:-Other}; fi
export RCLONE_CONFIG_R2_TYPE=s3
export RCLONE_CONFIG_R2_PROVIDER=$PROVIDER
export RCLONE_CONFIG_R2_ACCESS_KEY_ID=$R2_ACCESS_KEY_ID
export RCLONE_CONFIG_R2_SECRET_ACCESS_KEY=$R2_SECRET_ACCESS_KEY
export RCLONE_CONFIG_R2_ENDPOINT="https://$R2_ACCOUNT_ID.r2.cloudflarestorage.com"
export RCLONE_CONFIG_R2_REGION=auto
export RCLONE_CONFIG_R2_NO_CHECK_BUCKET=true   # token giới hạn một bucket không có quyền tạo bucket
B="r2:$R2_BUCKET"
RC_OPTS="--transfers 4 --checkers 8 --retries 2 --low-level-retries 5 --stats-one-line --stats 15s -v"

cmd=${1:-}; [ $# -eq 0 ] || shift
case "$cmd" in
  check)
    echo "== R2 check (bucket $R2_BUCKET, rclone $ver, provider $PROVIDER)"
    stamp=$(date +%s)-$$
    obj="_canary/$stamp.txt"
    tmp=$(mktemp)
    printf 'canary %s\n' "$stamp" > "$tmp"
    rclone copyto "$tmp" "$B/$obj"
    back=$(rclone cat "$B/$obj")
    rclone deletefile "$B/$obj"
    rm -f "$tmp"
    [ "$back" = "canary $stamp" ] || { echo "x  Nội dung đọc lại không khớp" >&2; exit 1; }
    echo "OK: ghi, đọc lại và xoá được"
    ;;
  ls)  rclone lsf --dirs-only "$B/${1:-}" ;;
  du)  rclone size "$B/${1:-}" ;;
  push)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh push <thư_mục_máy> <tiền_tố>" >&2; exit 1; }
    [ -d "$1" ] || { echo "x  Không có thư mục $1" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copy $RC_OPTS "$1" "$B/$2" ;;
  pull)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh pull <tiền_tố> <thư_mục_máy>" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copy $RC_OPTS "$B/$1" "$2" ;;
  clean)
    # Chỉ nhận đúng dạng A2-03/123456, nên không thể trỏ ra ngoài _work/
    printf '%s\n' "${1:-}" | grep -Eqx '[A-Z0-9]+-[0-9]+/[0-9]+' || { echo "x  Dùng: r2.sh clean <ID>/<số_lần_chạy>" >&2; exit 1; }
    rclone purge "$B/_work/$1" ;;
  exists)
    # mã 0 nếu có file, 1 nếu không có, 2 nếu lỗi mạng/khoá (để không nhầm "không có" với "không hỏi được")
    [ $# -eq 1 ] || { echo "Dùng: r2.sh exists <đường_dẫn_trên_R2>" >&2; exit 2; }
    d=$(dirname "$1"); f=$(basename "$1")
    out=$(rclone lsf --files-only --include "$f" "$B/$d" 2>/dev/null) || { rc=$?; [ "$rc" = 3 ] && exit 1; exit 2; }
    [ -n "$out" ] && exit 0 || exit 1 ;;
  get)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh get <đường_dẫn_trên_R2> <file_máy>" >&2; exit 1; }
    mkdir -p "$(dirname "$2")"
    # shellcheck disable=SC2086
    rclone copyto $RC_OPTS "$B/$1" "$2" ;;
  put)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh put <file_máy> <đường_dẫn_trên_R2>" >&2; exit 1; }
    [ -f "$1" ] || { echo "x  Không có file $1" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copyto $RC_OPTS "$1" "$B/$2" ;;
  *)
    sed -n '2,18p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
