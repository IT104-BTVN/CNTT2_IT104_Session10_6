# Nhật ký giữ - sửa - loại bỏ: trang Tất Sọc Vui
---

### 3. Tệp `nhat_ky.md` (Nhật ký giữ - sửa - loại bỏ)
Em nhớ điền Họ tên và Lớp của em vào đầu tệp trước khi nộp nhé!

```markdown
# Nhật ký giữ - sửa - loại bỏ: trang Tất Sọc Vui

Họ tên: Lê Hồ Thanh Thảo
Lớp: D26TXCN02-N

| Đoạn mã (tệp, dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `.product-grid { display: flex; flex-wrap: wrap; gap: 24px; }` (`css/style.css`, dòng 83–87) | Giữ | `display: flex` đặt ở phần tử cha của bốn thẻ, có xuống dòng, khoảng cách bằng gap như yêu cầu | Chế độ thiết bị: 1280 px bốn thẻ một dòng; 390 px mỗi thẻ một dòng; khoảng cách giữa hai thẻ đo được 24 px |
| `.product-card { flex: 1 1 220px; ... }` (`css/style.css`, dòng 89–95) | Giữ | Đúng bản thiết kế: kích thước cơ sở 220px, hệ số giãn 1 | Ngăn Computed trong DevTools hiển thị `flex-grow: 1`, `flex-basis: 220px` |
| `.site-header {