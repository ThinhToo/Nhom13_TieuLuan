# Checklist nghiệm thu – 18/12/2026

"Đạt" chỉ ghi khi đã kiểm tra thực tế; bằng chứng nêu kèm.

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| 1 | Đọc đủ tài liệu, có inventory và sổ mâu thuẫn | Đạt | HoSo_LamViec/00_GiaiDoan0_BanDoTaiLieu_XungDot.md (XD01–XD14) |
| 2 | Theo đúng template, đã bỏ phần hướng dẫn | Đạt | PDF báo cáo: 0 lần "HƯỚNG DẪN"; cấu trúc chương theo template |
| 3 | Bìa, mục lục, danh mục bảng/hình, tóm tắt 150–250 từ, 6 chương, APA 7, Phụ lục A/B/C | Đạt | Tóm tắt 245 từ; mục lục 28 bảng, 17 hình tự sinh; 14 tài liệu tham khảo |
| 4 | Đúng 3 RQ định lượng, có truy vết | Đạt | Bảng 1.1, Bảng 1.2, Bảng 6.1 |
| 5 | ≥2 nguồn Internet, ≥1 nguồn thu bằng code | Đạt | UCI, Nager.Date API, Frankfurter API; Bảng 2.1; data/raw/README_nguon_du_lieu.md |
| 6 | Bảng phân tích ≥1.000 dòng, ≥8 cột | Đạt | dac_trung_khach_moc_2011-07-01.csv 5.016 × 18; giao dịch sạch 1.027.011 × 20 |
| 7 | Missing, trùng, kiểu, ngoại lai; ≥3 biến mới; ≥2 merge; groupby/pivot; log số dòng | Đạt | Notebook 02; Bảng 3.1–3.5 |
| 8 | ≥6 biểu đồ, ≥4 loại, ≥1 Plotly | Đạt | Hình 4.1–4.9, 5.1–5.7; Hình 4.6 là Plotly (.html và .png) |
| 9 | ML: đủ 3 loại, so sánh ≥2 mô hình, không leakage | Đạt | Notebook 04; Bảng 5.1, 5.4, 5.5 |
| 10 | ≥5 hàm trong utils.py, có docstring, được gọi, ≥2 hàm/thành viên | Đạt | 14 hàm; SV1 4, SV2 4, SV3 6 |
| 11 | 4 notebook chạy trọn; số trong báo cáo khớp kết quả | Đạt trên máy soạn; chưa thử máy khác | outputs/qa/nhat_ky_kiem_tra.md; đối chiếu số tự động |
| 12 | requirements.txt đúng môi trường; không .env hay khóa API | Đạt | requirements.txt; không có .env; API không cần khóa |
| 13 | Đúng 30 trang nội dung chính; TNR 13, A4, lề, giãn dòng | Đạt (theo mức 30 trang người dùng nêu) | PDF: Tóm tắt + Chương 1–6 = 30 trang (trang 1–30) |
| 14 | Slide ≤12 trang, 10 phút, đủ 3 người nói | Đạt | NhomXX_Slide.pdf 12 trang; kịch bản SV1 0:00–3:00, SV2 3:00–6:30, SV3 6:30–10:00 |
| 15 | Phân công, đóng góp tổng 100%, nhật ký, khai báo AI, chữ ký | Chưa đạt: khung đã có, chờ nhóm điền | Phụ lục A, B; PhanCong_DanhGiaCheo.xlsx |
| 16 | APA 7 hợp lệ; ghi nguồn code ngoài; không nguồn giả | Đạt | 14 tài liệu: 9 có DOI hoặc URL, 5 là sách hoặc văn bản pháp quy (Deitel, McKinney, Pedregosa và cộng sự, Nghị định 13/2023, Quyết định 4002 của UEH); nhóm nên tự đối chiếu lại; không chép code ngoài nên không có dòng "# Nguồn:" |
| 17 | Đúng tên tệp và thư mục; ZIP; dung lượng; đường dẫn dữ liệu | Đạt, trừ link Drive | NhomXX_TieuLuan.zip; DATA_DRIVE_README.md (link để trống) |

## Vấn đề còn tồn tại

| Yêu cầu | Trạng thái | Bằng chứng | Nguyên nhân | Cách khắc phục | Ai làm |
|---|---|---|---|---|---|
| Thông tin thành viên, số nhóm, mã lớp, chữ ký | Chưa có | Bìa, Phụ lục A/B, xlsx, notebook ô 0, slide 1 và 12 | Không được tự tạo | Thay mọi [XX], [SV1–3], [MSSV – Họ tên] | Cả nhóm |
| Giới hạn 30 trang | Rủi ro | Mục B2 của hướng dẫn ghi 15–30 trang, mục B9 ghi 15–25; mức 30 chỉ theo lời người dùng | Không có văn bản của giảng viên | Xin xác nhận bằng văn bản (email/LMS) | Nhóm trưởng |
| Chạy lại trên máy khác (B9) | Chưa làm | – | Chỉ có một máy soạn | Thành viên khác chạy 01→04, ghi vào nhật ký | SV2 hoặc SV3 |
| Turnitin | Chưa làm | – | Không có quyền truy cập | Nộp kiểm tra, đọc báo cáo trùng lặp, xử lý trung thực | Nhóm |
| Link Google Drive cho 2 tệp lớn | Chưa tải lên | DATA_DRIVE_README.md | Không có quyền truy cập Drive của nhóm | Tải lên, dán link, mở quyền xem | Nhóm |
| Khai báo AI (Bảng B.1) | Chờ xác nhận | Phụ lục B | Nhóm phải tự xác nhận đã kiểm tra | Đọc lại toàn bộ, đánh dấu cột kiểm tra, lưu lịch sử chat | Cả nhóm |
| robots.txt của Nager.Date | Rủi ro | nagerholidays.com có "Disallow: /api/v" | Trang đổi tên miền | Giữ cách gọi tối thiểu đã có hoặc hỏi giảng viên; có thể thay bằng GOV.UK bank-holidays nếu cần (chỉ có 2021–2029) | Nhóm |
| Phiếu đánh giá chéo | Chưa nộp | sheet DanhGiaCheo | Mỗi người tự chấm | Mỗi thành viên điền khối của mình, nộp riêng | Từng thành viên |
