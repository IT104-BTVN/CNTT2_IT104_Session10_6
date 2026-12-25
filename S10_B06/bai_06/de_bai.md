# S10-B06 [Giỏi] Phản biện trang do AI sinh cho cửa hàng Tất Sọc Vui

- Mức độ: Giỏi (GOOD) · Thời gian dự kiến: 45 phút, chia 2 lượt · Mức AI: AI-2 (được nhờ AI giải thích thông báo của công cụ và đề xuất cách sửa; mọi đề xuất phải tự kiểm chứng bằng công cụ và ghi vào nhật ký)
- Kiến thức: soát một trang do AI viết bằng kiến thức Session 01 đến Session 09 (thẻ ngữ nghĩa, ảnh, liên kết, biểu mẫu; màu, chữ, bộ chọn, Google Fonts; mô hình hộp, `rem`; Flexbox)

Tệp phát: `S10_B06.zip`, giải nén rồi mở thư mục `S10_B06/bai_06` (link tải gắn trên LMS)

## 1. Bối cảnh

Bạn Vy cùng lớp làm trang chủ cho cửa hàng "Tất Sọc Vui" của một nhóm bạn bán tất ở chợ đêm sinh viên. Vy gửi cho một trợ lý AI yêu cầu kèm bản thiết kế và nhận về `index.html`, `css/style.css`. Mở trên máy tính thấy ổn, Vy định gửi đường dẫn cho nhóm tối nay, nhưng nhờ bạn soát trước theo đúng yêu cầu đã gửi. Cửa hàng và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

Thư mục `phan_bien_ma_ai/` (bạn làm ngay trong thư mục này):

- `yeu_cau_gui_ai.md`: yêu cầu và bản thiết kế Vy đã gửi cho AI. Chỉ đọc.
- `index.html`, `css/style.css`: trang AI viết. Trang có một số vấn đề thuộc phạm vi Session 01 đến 09; đề không nói bao nhiêu và ở đâu. Phần lớn trang là đúng.
- `images/`: ảnh của trang.
- `nhat_ky.md`: mẫu nhật ký giữ - sửa - loại bỏ, có sẵn một dòng ví dụ.
- `kiem_tra.py`: script kiểm quy tắc chung của môn (cần thư mục `cong_cu` nằm cạnh `bai_06`).

## 3. Việc cần làm

**Chia lượt làm.** Bài dài nên làm thành 2 lượt, mỗi lượt không quá 30 phút; xong lượt nào lưu lại lượt đó, nghỉ rồi làm tiếp.

| Lượt | Phút | Làm | Dừng được khi |
|---|---|---|---|
| 1 | 25 | Bước 1, 2: soát bằng bốn nguồn, sửa trong tệp | Script đạt hết, trang đúng yêu cầu ở ba bề rộng |
| 2 | 20 | Bước 3, 4, 5: viết nhật ký, điền bảng công cụ | Nhật ký đủ 6 dòng |

1. Dùng đủ bốn nguồn bằng chứng: script (`python kiem_tra.py` trong thư mục `phan_bien_ma_ai`), trình kiểm W3C cho HTML và CSS, DevTools (ngăn Computed, đo vị trí, chế độ thiết bị ở 390, 768, 1280 px), và so trang với từng dòng của bảng trong `yeu_cau_gui_ai.md`. Mỗi công cụ thấy một phần khác nhau; có vấn đề chỉ một công cụ thấy.
2. Với mỗi vấn đề: chỉ ra dòng trong tệp, nêu hậu quả với người xem trang, sửa ngay trong tệp.
3. Ghi nhật ký giữ - sửa - loại bỏ vào `nhat_ky.md`: ít nhất 6 dòng, trong đó ít nhất 2 dòng "Giữ" cho đoạn bạn đã soát và thấy đúng. Cột bằng chứng ghi điều công cụ báo hoặc số bạn đo được (kèm bề rộng màn hình lúc đo), không ghi "em thấy". Vừa soát vừa ghi nháp để lượt 2 chỉ còn chép lại.
4. Điền bảng "Công cụ nào thấy vấn đề nào" trong `nhat_ky.md`.
5. Nếu có nhờ AI: ghi ở cuối nhật ký bạn đã hỏi gì, đề xuất nào giữ, đề xuất nào loại và vì sao.

## 4. Kết quả mong đợi

- Trang đúng từng dòng của bảng yêu cầu ở 390, 768, 1280 px.
- Trình kiểm W3C: 0 lỗi, 0 cảnh báo cho HTML; 0 lỗi cho CSS.
- Không phần tử nào tràn ra ngoài màn hình 390 px; nội dung của trang không mất câu nào.
- `python kiem_tra.py` báo mọi mục đạt. Script đạt hết chưa có nghĩa là trang đã ổn: nó chỉ kiểm quy tắc chung của môn, không biết yêu cầu Vy đã gửi, không đo vị trí các khối.

## 5. Tự kiểm trước khi nộp

- Chạy lại `python kiem_tra.py`, gửi lại hai tệp tới trình kiểm W3C, mở lại chế độ thiết bị ở cả ba bề rộng sau khi sửa.
- Mỗi thay đổi trong tệp có một dòng nhật ký.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `phan_bien_ma_ai` (nằm trong `bai_06`).
2. Chọn Terminal > New Terminal.
3. Gõ `python kiem_tra.py` rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py`; macOS thử `python3 kiem_tra.py`.

Lỗi thường gặp:

- Chỉ sửa điều script báo rồi dừng.
- Che thanh cuộn ngang bằng một thuộc tính chưa học thay vì tìm phần tử gây tràn: phần bị che vẫn nằm ngoài màn hình, người xem không với tới.
- Sửa một vấn đề bố cục bằng con số "cho vừa" (lề, chiều cao đặt tay): đúng ở một bề rộng, lệch ở bề rộng khác. Nhờ AI viết lại cả tệp rồi nộp.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B06` (ví dụ `CNTT1_IT104_S10_B06`). Ở gốc kho có thư mục `phan_bien_ma_ai` gồm `index.html`, `css/style.css` đã sửa, `images/`, `nhat_ky.md`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
