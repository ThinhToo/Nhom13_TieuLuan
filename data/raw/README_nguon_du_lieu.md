# data/raw – Dữ liệu gốc (không chỉnh sửa)

Nhóm [XX] – BIT22, UEH. Các tệp trong thư mục này giữ nguyên như khi thu thập; mọi xử lý nằm trong notebook 02.

| Tệp | Nguồn | Cách lấy | Ngày truy cập | Kích thước (byte) | MD5 | Giấy phép |
|---|---|---|---|---|---|---|
| `online_retail_II.xlsx` | UCI Machine Learning Repository, Online Retail II (Chen, 2012), https://doi.org/10.24432/C5CG6D | Tệp xlsx của học phần; đối chiếu với tệp zip tải lại từ UCI ngày 18/12/2026: cùng kích thước, cùng MD5 | 18/12/2026 (đối chiếu) | 45.622.278 | ed54ccfc5d358481c399cc11d0a244be | CC BY 4.0 |
| `nager_GB_2009_2026-12-18.json`, `nager_GB_2010_…`, `nager_GB_2011_…` | Nager.Date API v3, https://date.nager.at/api/v3/PublicHolidays/{năm}/GB | `goi_api_json` (utils.py) trong notebook 01; 13 bản ghi/năm | 18/12/2026 | 3.337 mỗi tệp | xem notebook 01 | Mã nguồn MIT (github.com/nager/Nager.Date) |
| `frankfurter_GBP_EUR_USD_2009-12-01_2011-12-09_2026-12-18.json` | Frankfurter API (tỷ giá tham chiếu ECB), https://api.frankfurter.dev/v1/ | `goi_api_json` trong notebook 01; 523 ngày | 18/12/2026 | 32.419 | xem notebook 01 | Mã nguồn MIT (github.com/lineofflight/frankfurter); dữ liệu ECB |

Ghi chú

- Tên tệp JSON kèm ngày thu thập. Chạy lại notebook 01 vào ngày khác sẽ tạo tệp mới mang ngày đó; notebook 02 đọc tệp mới nhất.
- robots.txt (kiểm tra 18/12/2026): Frankfurter cho phép (`Allow: /`). Tên miền date.nager.at chuyển hướng sang nagerholidays.com, nơi robots.txt có dòng `Disallow: /api/v`. Nhóm chỉ gọi 3 lần, có nghỉ giữa các lần, lưu kết quả cục bộ và nêu rủi ro này trong Mục 2.4 của báo cáo.
- Dữ liệu không chứa họ tên, địa chỉ hay thông tin liên lạc; `Customer ID` là mã nội bộ. Nhóm không tái nhận dạng khách hàng.
- Nếu tệp nộp vượt giới hạn dung lượng, xem `DATA_DRIVE_README.md` ở thư mục gốc.
