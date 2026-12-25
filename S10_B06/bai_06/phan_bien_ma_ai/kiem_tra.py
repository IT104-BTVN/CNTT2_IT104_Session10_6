"""Phần 7 - kiểm các quy tắc chung của môn trên trang do AI sinh (index.html và css/style.css nằm cạnh tệp này).
    python kiem_tra.py
    python kiem_tra.py duong/dan/index.html

Script chỉ kiểm quy tắc chung áp dụng cho mọi trang có tệp CSS của môn; nó không biết bản thiết kế bạn Vy đã gửi,
không biết trang trông thế nào ở từng bề rộng, không đo vị trí các khối. Kết quả của script là một trong bốn nguồn bằng chứng
của bài, cùng với trình kiểm W3C (HTML và CSS), DevTools (ngăn Styles, Computed, chế độ thiết bị) và việc so trang với
bản thiết kế ở 390 px, 768 px, 1280 px.
"""
import sys
from pathlib import Path

goc = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(goc / "tools" if (goc / "tools").is_dir() else goc / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py. Giữ nguyên thư mục tools nằm cạnh thư mục practice-lab.")

k = BaiKiemCss(__file__, "Bài tập Session 10, phần 7 (trang do AI sinh)", mac_dinh="index.html")
k.bo_khung()
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.dan_y()
k.mot_main()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.ten_lop_quy_uoc()
k.kiem_tep_css_s10()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
