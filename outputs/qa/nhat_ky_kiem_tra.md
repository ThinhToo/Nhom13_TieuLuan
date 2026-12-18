# Nhật ký kiểm tra tái lập – 18/12/2026

Môi trường: Python 3.15.2, Windows; thư viện theo `requirements.txt`. Mỗi notebook chạy trên kernel mới (tương đương Restart & Run All) bằng nbclient, thư mục làm việc là thư mục gốc dự án.

| Notebook | Kết quả | Thời gian | Ô lỗi | Cảnh báo trong output |
|---|---|---|---|---|
| 01_thu_thap.ipynb | Chạy trọn | 91 giây | 0 | 0 |
| 02_lam_sach.ipynb | Chạy trọn | 78 giây | 0 | 0 |
| 03_eda_truc_quan.ipynb | Chạy trọn | 26 giây | 0 | 0 |
| 04_mo_hinh.ipynb | Chạy trọn | 69 giây | 0 | 0 |

Chỉ số chính sau lần chạy cuối (outputs/metrics/05_tong_hop_chi_so.csv), trùng với lần chạy trước:

- Phân lớp, Random Forest – A: PR-AUC test 0,4998 (tỷ lệ nền 0,1547; quy tắc tần suất 0,4326); ngưỡng 0,4842; Precision 0,4806; Recall 0,5103; F1 0,495.
- Phân cụm: k = 4, Silhouette 0,3653.
- Hồi quy, Random Forest: MAE £10.390,6; baseline £13.065,4; cải thiện 20,47%; R² 0,4589.

Kiểm tra khác:

- Lần gọi API ngày 18/12/2026: 4 yêu cầu, đều trả HTTP 200 ngay lần đầu (outputs/metrics/01_nhat_ky_goi_api.csv).
- MD5 của `data/raw/online_retail_II.xlsx` trùng với tệp trong `online_retail_ii.zip` tải lại từ UCI ngày 18/12/2026: ed54ccfc5d358481c399cc11d0a244be.
- Mọi con số trong báo cáo (Tóm tắt → Chương 6) được đối chiếu tự động với output notebook và tệp metrics. 6 số không khớp trực tiếp đều là số suy ra hoặc làm tròn (ví dụ 89,1% = 56,7% + 32,4%; £232.000/năm = £470.809 ÷ 24,3 tháng × 12) hoặc số nguồn ngoài (GOV.UK 2021–2029), và đã được rà tay.
- Báo cáo PDF: phần chính (Tóm tắt → Chương 6) đúng 30 trang; A4, lề trái 3 cm, Times New Roman 13, giãn dòng 1,3.

Chưa kiểm tra: chạy lại trên máy của một thành viên khác (mục B9 của hướng dẫn); Turnitin.
