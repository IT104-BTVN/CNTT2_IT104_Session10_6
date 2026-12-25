# Yêu cầu bạn Vy đã gửi cho trợ lý AI

Vy chép nguyên văn yêu cầu dưới đây vào một trợ lý AI, nhận về `index.html`, `css/style.css` nằm cạnh tệp này (thư mục `images` do Vy tự chép vào). Cửa hàng, sản phẩm và mọi tên trong bài là hư cấu.

> Viết giúp mình trang chủ cho cửa hàng "Tất Sọc Vui" (bán tất cotton cho sinh viên). Chỉ dùng HTML và một tệp CSS ngoài `css/style.css`, không JavaScript, không thư viện ngoài, chỉ Google Fonts. Dàn trang bằng Flexbox; không float, không bảng để dàn trang, không media query, không Grid. Trang có: phần đầu trang (ảnh logo `images/logo.png` 150 x 30, menu ba liên kết "Sản phẩm", "Chọn size", "Liên hệ", ô tìm kiếm và nút "Giỏ hàng (0)"); tiêu đề trang; mục "Bán chạy tuần này" có bốn thẻ sản phẩm (ảnh 480 x 360, tên, giá); chân trang bốn cột "Tất Sọc Vui", "Hỗ trợ", "Cửa hàng", "Liên hệ". Đặt tên lớp tiếng Anh theo vai trò: `site-header`, `logo`, `main-nav`, `shop-tools`, `search-form`, `cart-link`, `product-grid`, `product-card`, `product-name`, `product-price`, `site-footer`, `footer-columns`, `footer-col`. Làm đúng bản thiết kế sau:

## Bản thiết kế của trang

| Tên màu | Mã | Dùng cho |
|---|---|---|
| Nền trang | `#fafafa` | nền cả trang |
| Chữ chính | `#22252e` | chữ thân bài, chữ nút Giỏ hàng |
| Xanh than (màu chính) | `#29335c` | tiêu đề, liên kết menu, viền dưới phần đầu trang, nền chân trang |
| Đỏ đất | `#b5401e` | giá sản phẩm |
| Vàng nghệ | `#f3a712` | nền nút Giỏ hàng, liên kết ở chân trang |
| Trắng | `#ffffff` | nền phần đầu trang, nền thẻ, chữ chân trang |

Phông: Nunito (Google Fonts) độ đậm 400 và 700, danh sách dự phòng `Nunito, Arial, sans-serif`.

| Vùng, thành phần | Yêu cầu |
|---|---|
| Phần đầu trang | Hàng ngang, xuống dòng khi hết chỗ; logo sát trái, nhóm tìm kiếm và giỏ hàng sát phải, menu ở giữa; **ba khối căn giữa theo chiều dọc**; khoảng cách 16px; đệm 12px trên dưới, 24px trái phải; viền dưới 3px nét liền xanh than; nền trắng |
| Menu | Hàng ngang, khoảng cách 20px, không dấu đầu dòng; liên kết 700, bỏ gạch chân, xanh than |
| Nhóm tìm kiếm và giỏ hàng | Hàng ngang, xuống dòng khi hết chỗ, căn giữa theo chiều dọc, khoảng cách 16px |
| Ô tìm kiếm | Đệm 8px 12px, viền 1px `#b8bccc`, bo góc 8px; **trên điện thoại 390 px trang không cuộn ngang** |
| Nút Giỏ hàng | Đệm 8px 16px, bo góc 8px, 700, chữ chính trên nền vàng nghệ |
| Lưới sản phẩm | Hàng ngang, xuống dòng khi hết chỗ, khoảng cách 24px; mỗi thẻ co giãn: kích thước cơ sở 220px, hệ số giãn 1 |
| Thẻ sản phẩm | Đệm 16px, viền 1px `#dfe1ea`, bo góc 12px, nền trắng; ảnh rộng bằng thẻ, giữ tỷ lệ |
| Chân trang | Đệm 32px 24px, chữ trắng trên nền xanh than; liên kết vàng nghệ; **bốn cột co giãn bằng Flexbox** (hàng `footer-columns` xuống dòng khi hết chỗ, khoảng cách 24px; mỗi cột `footer-col` có kích thước cơ sở 160px, hệ số giãn 1) |

Chữ trên mọi nền đạt tương phản từ 4,5 : 1. Trang đúng ở 390 px, 768 px và 1280 px.
