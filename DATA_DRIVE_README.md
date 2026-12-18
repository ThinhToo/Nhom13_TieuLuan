# Dữ liệu dung lượng lớn – phương án Google Drive

Tệp nén `NhomXX_TieuLuan.zip` **không chứa** hai tệp dữ liệu dưới đây để không vượt giới hạn 50 MB. Mọi tệp khác (4 notebook, utils.py, dữ liệu API thô, các bảng đã xử lý nhỏ, hình, bảng kết quả) đều có trong ZIP.

| Tệp | Kích thước | Vị trí đặt lại | Cách lấy lại nếu không có link |
|---|---|---|---|
| `online_retail_II.xlsx` | 45.622.278 byte (MD5 ed54ccfc5d358481c399cc11d0a244be) | `data/raw/` | Tải `online_retail_ii.zip` tại https://doi.org/10.24432/C5CG6D (UCI, CC BY 4.0), giải nén; đối chiếu MD5 như trên (notebook 01 in MD5 của tệp ở Mục 2) |
| `giao_dich_sach.csv.gz` | 19.854.770 byte | `data/processed/` | Chạy notebook `02_lam_sach.ipynb` (khoảng 1,5 phút) |

**Link Google Drive (nhóm tự tải lên và dán link, đặt quyền "Bất kỳ ai có đường liên kết đều xem được"):** [DÁN LINK DRIVE TẠI ĐÂY]

Trạng thái: **chưa tải lên Drive.** Nhóm cần tự tải hai tệp trên lên Drive của một thành viên, dán link vào dòng trên và vào ô nộp bài trên LMS.

Thứ tự chạy lại toàn bộ: `pip install -r requirements.txt` → đặt `online_retail_II.xlsx` vào `data/raw/` → chạy lần lượt 01 → 02 → 03 → 04 (Restart & Run All). Notebook 01 gọi lại API và lưu JSON mới mang ngày chạy; nếu không có mạng, notebook 01 sẽ báo lỗi (tệp dự phòng chỉ dùng được khi trùng ngày). Khi đó có thể bỏ qua 01: notebook 02 tự đọc tệp JSON mới nhất đã có trong `data/raw/`, nên 02 → 04 vẫn chạy được.
