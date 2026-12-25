# A2-03 — chỗ thiếu nguồn (đọc ngày 2026-12-25)

## 1. Core Inventory: present perfect ở A2
- Thiếu: bậc và câu mẫu của present perfect, từ giải trí A2.
- Đã thử: PDF trên eaquals.org (Core Inventory và posters 2018), PDF trên teachingenglish.org.uk (tải được, chữ nén, không đọc được, máy không có pdftoppm); bản Scribd (lỗi tải). Kết quả tìm kiếm có nhắc câu «Have you ever been to Greece?» ở A2, nhưng đó là tóm tắt tìm kiếm, không phải trang đã đọc, nên không dùng.
- Vì sao quan trọng: chưa xác nhận được bậc A2 của trục. Trang present perfect đọc được của British Council ghi B1–B2.

## 2. CEFR can-do A2
- Đã thử: coe.int, bảng 3.3 (403).
- Vì sao quan trọng: đặc tả không có can-do làm mốc.

## 3. Cambridge Grammar và Cambridge Dictionary
- Đã thử: present perfect simple (cả đường dẫn /us/), mục concert (403).
- Vì sao quan trọng: nhà in thứ hai phải lấy là EF, ngoài danh sách của skill.

## 4. Nhãn bậc của concert và singer
- Đã thử: Cambridge (403); Oxford Learner's Dictionaries concert, festival, museum (403); danh sách A2 Key PDF (không đọc được chữ); englishprofile.org (404). LanGeek có concert nhưng không gắn bậc từng từ.
- Vì sao quan trọng: chưa chắc hai từ của tập đúng bậc A2. Cần người kiểm trước khi soạn bài.

## 5. Câu trả lời ngắn đầy đủ
- Thiếu: Yes, she/he has. No, I haven't. và các ngôi khác.
- Đã thử: Oxford Learner's Dictionaries (403; chỉ thấy trong tóm tắt tìm kiếm); EF present perfect (không có mục này); British Council «Questions and negatives» (không có).
- Vì sao quan trọng: người học chỉ được dạy «Yes, I have» và «No, she hasn't».

## 6. been / gone
- Mới một nhà in (British Council). Trang Cambridge «been or gone» chỉ thấy trong kết quả tìm kiếm.

## 7. Cột Rồi trong planning.md chưa đặt
- Đã thử: chạy `lesson_row.py`; shell không khởi động được (sandbox thiếu `socat`). Không sửa tay ô trạng thái.
- Lần chạy sửa (2026-12-25): chạy lại lệnh `mark`, vẫn lỗi «socat not installed». Kiểm tra «cần Rồi hoặc Reviewed» vẫn chưa qua.
- Vì sao quan trọng: hàng còn «Chưa» thì bước này không qua. Cần cài `socat` trên máy chạy (cùng `bubblewrap`), rồi chạy lại.
- Cần làm: `uv run skills/create_new_lessons/lesson-academic-spec/scripts/lesson_row.py mark A2-03 --project-root .`
