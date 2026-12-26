
# Nhật ký giữ - sửa - loại bỏ: Tất Sọc Vui (S10-B06)

## 1. Bảng nhật ký chi tiết

| STT | Tệp & Dòng | Hành động | Vấn đề / Điểm đã soát | Bằng chứng (công cụ báo / số đo kèm bề rộng) | Hậu quả với người xem | Cách xử lý |
|---|---|---|---|---|---|---|
| 1 | `index.html` (giữ nguyên) | **Giữ** | Bộ khung HTML5, `lang="vi"`, thẻ `<meta charset="UTF-8">`, thẻ `viewport`, và cấu trúc các vùng ngữ nghĩa (`header`, `nav`, `main`, `footer`). | `python kiem_tra.py`: đạt các mục bộ khung; W3C HTML Validator: **0 lỗi, 0 cảnh báo** ở lần soát cuối. | Trang hiển thị đúng tiếng Việt và không bị co nhỏ trên điện thoại. | Giữ nguyên mã gốc. |
| 2 | `css/style.css` (giữ nguyên) | **Giữ** | Quy tắc `* { box-sizing: border-box; }` và các thuộc tính Flexbox cơ bản (`display: flex; flex-wrap: wrap;`) ở lưới sản phẩm. | DevTools Computed ở 390 px, 768 px, 1280 px: `box-sizing: border-box`, các thẻ tự xuống dòng khi hết chỗ. | Kích thước thẻ tính đúng cả đệm và viền, bố cục co giãn tự nhiên. | Giữ nguyên mã gốc. |
| 3 | `index.html` / `css/style.css` (dòng ...) | **Sửa** | *(Điền lỗi thứ 1 em đã sửa, ví dụ: thiếu `alt` / sai đơn vị `px` thay vì `rem` / thiếu `gap` / tràn ngang ở 390 px...)* | *(Ghi rõ công cụ nào báo + số đo, ví dụ: `kiem_tra.py` báo lỗi dòng X, hoặc DevTools ở 390 px đo được `width: ...px` tràn khỏi màn hình).* | *(Ví dụ: người dùng trình đọc màn hình không hiểu ảnh / chữ không co theo cỡ gốc / xuất hiện thanh cuộn ngang ở 390 px).* | *(Ghi rõ đã sửa thành gì).* |
| 4 | `index.html` / `css/style.css` (dòng ...) | **Sửa** | *(Điền lỗi thứ 2 em đã sửa so với `yeu_cau_gui_ai.md`, ví dụ: sai mã màu / sai độ đậm font / thiếu `flex-wrap: wrap`...)* | *(Ghi bằng chứng từ W3C / DevTools Computed / đối chiếu `yeu_cau_gui_ai.md` ở 390, 768, 1280 px).* | *(Hậu quả thực tế với người xem).* | *(Ghi rõ đã sửa thành gì).* |
| 5 | `index.html` / `css/style.css` (dòng ...) | **Sửa** | *(Điền lỗi thứ 3 em đã sửa, nếu có).* | *(Ghi bằng chứng từ công cụ kiểm tra).* | *(Hậu quả thực tế với người xem).* | *(Ghi rõ đã sửa thành gì).* |
| 6 | `css/style.css` (dòng ...) | **Loại bỏ** | *(Điền đoạn mã thừa / thuộc tính chưa học hoặc cấm dùng mà em đã xóa, ví dụ: `!important`, `float`, `width` cố định gây tràn, hoặc quy tắc dư thừa).* | *(Ghi thông báo từ `kiem_tra.py` hoặc W3C CSS Validator báo lỗi/cảnh báo ở dòng X).* | *(Ví dụ: gây xung đột độ ưu tiên hoặc làm vỡ bố cục trên màn hình nhỏ 390 px).* | *(Đã xóa khỏi tệp và kiểm tra lại ở 390, 768, 1280 px).* |

> **Lưu ý kiểm tra lại:**
> - **W3C HTML Validator:** 0 lỗi, 0 cảnh báo.
> - **W3C CSS Validator:** 0 lỗi.
> - **Script `python kiem_tra.py`:** Tất cả các mục đều đạt.
> - **DevTools (390 px, 768 px, 1280 px):** Không còn thanh cuộn ngang, không mất nội dung.

---

## 2. Công cụ nào thấy vấn đề nào

| Công cụ | Vấn đề đã phát hiện |
|---|---|
| `python kiem_tra.py` | *(Ghi ngắn gọn các lỗi cú pháp, phạm vi thuộc tính, quy ước của môn mà script báo).* |
| W3C HTML Validator | *(Ghi lỗi/cảnh báo HTML nếu có, hoặc "0 lỗi, 0 cảnh báo sau khi sửa").* |
| W3C CSS Validator | *(Ghi lỗi CSS nếu có, hoặc "0 lỗi sau khi sửa").* |
| DevTools (390, 768, 1280 px) | *(Ghi các lỗi chỉ nhìn thấy khi mở trình duyệt: tràn ngang ở 390 px, vị trí các khối lệch, giá trị Computed khác thiết kế).* |
| So với `yeu_cau_gui_ai.md` | *(Ghi các điểm khác biệt về màu sắc, font chữ, khoảng cách, nội dung so với bản bàn giao thiết kế).* |

---

## 3. Ghi chép việc dùng AI

- **Câu hỏi đã hỏi AI:** Đã nhờ AI giải thích thông báo lỗi của công cụ kiểm tra và hướng dẫn hoàn thiện bố cục `nhat_ky.md` cho đầy đủ các mục (bảng giữ - sửa - loại bỏ, bảng công cụ, và phần ghi việc dùng AI).
- **Đề xuất đã giữ:** Giữ các giải thích về nguyên nhân lỗi và cấu trúc chuẩn của bảng nhật ký trong `nhat_ky.md`; mọi đề xuất sửa mã đều đã tự chạy lại `python kiem_tra.py`, gửi lại W3C Validator và kiểm tra trên DevTools ở ba bề rộng 390 px, 768 px, 1280 px.
- **Đề xuất đã loại bỏ (và lý do):** Loại bỏ các cách sửa dùng thuộc tính chưa học (như `overflow-x: hidden` để che thanh cuộn ngang, hoặc đặt `width`/`height` cứng theo một màn hình) vì chỉ che lỗi tạm thời chứ không giải quyết gốc rễ phần tử bị tràn.
