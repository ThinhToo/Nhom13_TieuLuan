"""
utils.py – Các hàm dùng chung cho tiểu luận
"Dự báo rủi ro hủy đơn của khách hàng và đề xuất chính sách giảm thất thoát
doanh thu cho nhà bán lẻ quà tặng trực tuyến tại Anh" (Nhóm [XX], BIT22 – UEH).

Mỗi hàm ghi rõ tác giả chính trong docstring ([SV1], [SV2], [SV3] – nhóm tự
điền họ tên). Tất cả các hàm đều được gọi trong ít nhất một notebook
01_thu_thap → 04_mo_hinh.
"""

from __future__ import annotations

import json
import time
import urllib.robotparser
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import numpy as np
import pandas as pd
import requests

# ---------------------------------------------------------------------------
# Hằng số dùng chung
# ---------------------------------------------------------------------------
RANDOM_STATE = 42
USER_AGENT = "BIT22-student-project/1.0 (educational use)"

# Mã không phải hàng hóa (phí vận chuyển, điều chỉnh, chiết khấu, phí sàn,
# mẫu thử, phiếu quà tặng, sản phẩm thử nghiệm). Danh sách lập từ việc rà soát
# 38 mã (sau chuẩn hóa chữ hoa) không theo dạng 5 chữ số trong notebook 02 (Mục 3).
MA_DICH_VU = {
    "POST", "DOT", "C2", "C3", "M", "D", "S", "B", "BANK CHARGES", "ADJUST",
    "ADJUST2", "AMAZONFEE", "CRUK", "TEST001", "TEST002", "GIFT",
}


# ===========================================================================
# [SV1] – Thu thập dữ liệu và kiểm tra chất lượng
# ===========================================================================
def kiem_tra_robots(url: str, user_agent: str = USER_AGENT) -> dict:
    """Đọc robots.txt của tên miền chứa `url` và cho biết đường dẫn có bị chặn không.

    Tác giả: [SV1]

    Tham số
    -------
    url : str
        Đường dẫn cần kiểm tra (ví dụ endpoint API).
    user_agent : str
        Chuỗi User-Agent mà chương trình sử dụng.

    Trả về
    ------
    dict gồm: robots_url, duoc_phep (True/False/None nếu không đọc được),
    noi_dung (tối đa 500 ký tự đầu của robots.txt) và ghi_chu.
    """
    p = urlparse(url)
    robots_url = f"{p.scheme}://{p.netloc}/robots.txt"
    ket_qua = {"robots_url": robots_url, "duoc_phep": None, "noi_dung": "", "ghi_chu": ""}
    try:
        r = requests.get(robots_url, timeout=10, headers={"User-Agent": user_agent})
        r.raise_for_status()
        ket_qua["noi_dung"] = r.text[:500]
        if r.url != robots_url:
            ket_qua["ghi_chu"] = f"robots.txt được chuyển hướng tới {r.url}"
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(r.text.splitlines())
        ket_qua["duoc_phep"] = rp.can_fetch(user_agent, url)
    except requests.RequestException as e:
        ket_qua["ghi_chu"] = f"Không đọc được robots.txt: {type(e).__name__}"
    return ket_qua


def goi_api_json(url: str, tep_luu: str | Path, params: dict | None = None,
                 timeout: int = 15, so_lan_thu: int = 3, nghi_giay: float = 1.0):
    """Gọi một API trả JSON, có thử lại giới hạn, và lưu nguyên văn phản hồi vào tệp.

    Tác giả: [SV1]

    Quy trình: gửi GET với `timeout`; gọi `raise_for_status()` để bắt lỗi HTTP;
    nếu lỗi thì nghỉ `nghi_giay` × số lần đã thử (time.sleep) rồi thử lại,
    tối đa `so_lan_thu` lần. Thành công thì ghi JSON thô (không chỉnh sửa)
    vào `tep_luu`. Nếu cả `so_lan_thu` lần đều thất bại mà `tep_luu` đã tồn tại
    từ lần thu thập trước, hàm đọc lại tệp đó (phương án dự phòng) và báo rõ.

    Trả về
    ------
    (du_lieu, thong_tin) – du_lieu là đối tượng JSON; thong_tin là dict gồm
    url, ma_http, so_lan_goi, nguon ('api' hoặc 'tep_du_phong'), thoi_diem.
    """
    tep_luu = Path(tep_luu)
    loi_cuoi = None
    for lan in range(1, so_lan_thu + 1):
        try:
            r = requests.get(url, params=params, timeout=timeout,
                             headers={"User-Agent": USER_AGENT})
            r.raise_for_status()
            du_lieu = r.json()
            tep_luu.parent.mkdir(parents=True, exist_ok=True)
            tep_luu.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=1), encoding="utf-8")
            return du_lieu, {"url": r.url, "ma_http": r.status_code, "so_lan_goi": lan,
                             "nguon": "api", "thoi_diem": pd.Timestamp.now().isoformat(timespec="seconds")}
        except (requests.RequestException, ValueError) as e:
            loi_cuoi = e
            print(f"  Lần {lan}/{so_lan_thu} lỗi: {type(e).__name__}: {str(e)[:120]}")
            if lan < so_lan_thu:
                time.sleep(nghi_giay * lan)
    if tep_luu.exists():
        print(f"  API không phản hồi; dùng tệp dự phòng đã lưu: {tep_luu.name}")
        return json.loads(tep_luu.read_text(encoding="utf-8")), {
            "url": url, "ma_http": None, "so_lan_goi": so_lan_thu, "nguon": "tep_du_phong",
            "thoi_diem": pd.Timestamp.now().isoformat(timespec="seconds")}
    raise RuntimeError(f"Không lấy được dữ liệu từ {url}: {loi_cuoi}")


def tom_tat_chat_luong(df: pd.DataFrame) -> pd.DataFrame:
    """Lập bảng chất lượng dữ liệu cho từng cột: kiểu, số thiếu, % thiếu, số giá trị khác nhau, ví dụ.

    Tác giả: [SV1]

    Dùng ở notebook 01 (kiểm toán dữ liệu thô) và 02 (kiểm tra sau làm sạch).
    """
    bang = pd.DataFrame({
        "kieu": df.dtypes.astype(str),
        "so_thieu": df.isna().sum(),
        "pct_thieu": (df.isna().mean() * 100).round(2),
        "so_gia_tri_khac_nhau": df.nunique(dropna=True),
        "vi_du": [df[c].dropna().iloc[0] if df[c].notna().any() else None for c in df.columns],
    })
    bang.index.name = "cot"
    return bang


# ===========================================================================
# [SV2] – Làm sạch và biến đổi dữ liệu
# ===========================================================================
class NhatKyLamSach:
    """Ghi nhật ký làm sạch (Bảng 3.1): bước, thao tác, lý do, số dòng trước/sau.

    Tác giả: [SV2]

    Cách dùng: `nk = NhatKyLamSach(); df = nk.ghi(df_moi, df_cu, "thao tác", "lý do")`.
    Phương thức `bang()` trả DataFrame để in và lưu CSV.
    """

    def __init__(self):
        self._dong = []

    def ghi(self, df_sau: pd.DataFrame, so_dong_truoc: int, thao_tac: str, ly_do: str) -> pd.DataFrame:
        """Thêm một bước vào nhật ký và trả lại chính `df_sau` để viết nối tiếp."""
        self._dong.append({"Bước": len(self._dong) + 1, "Thao tác": thao_tac, "Lý do": ly_do,
                           "Số dòng trước": int(so_dong_truoc), "Số dòng sau": int(len(df_sau)),
                           "Chênh lệch": int(len(df_sau) - so_dong_truoc)})
        return df_sau

    def bang(self) -> pd.DataFrame:
        """Trả nhật ký dưới dạng DataFrame."""
        return pd.DataFrame(self._dong)


def gan_co_ma_dich_vu(stock_code: pd.Series) -> pd.Series:
    """Trả Series bool: True nếu StockCode là mã dịch vụ/điều chỉnh (không phải hàng hóa).

    Tác giả: [SV2]

    Quy tắc: mã thuộc tập MA_DICH_VU (không phân biệt hoa thường) hoặc bắt đầu
    bằng 'gift_0001_' (phiếu quà tặng). Các mã DCGS…, SP1002 là hàng hóa thật
    (có mô tả sản phẩm) nên KHÔNG bị gắn cờ.
    """
    s = stock_code.astype(str).str.strip()
    return s.str.upper().isin(MA_DICH_VU) | s.str.lower().str.startswith("gift_0001_")


def tao_bien_giao_dich(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo các biến mới ở cấp dòng giao dịch và trả về bản sao DataFrame.

    Tác giả: [SV2]

    Biến tạo mới:
      - LineValue      = Quantity × Price (£; âm với dòng hủy)
      - IsCancelled    = 1 nếu mã hóa đơn bắt đầu bằng 'C' (chỉ dùng để mô tả/tạo nhãn,
                         KHÔNG đưa vào đặc trưng dự báo)
      - SalesValue     = LineValue nếu không hủy, ngược lại 0
      - CancelledValue = |LineValue| nếu hủy, ngược lại 0
      - IsProduct      = 1 nếu không phải mã dịch vụ (xem gan_co_ma_dich_vu)
      - HasCustomerID  = 1 nếu có mã khách hàng
      - InvoiceDay, YearMonth, DayOfWeek (0 = Thứ Hai), Hour, IsUK
    """
    d = df.copy()
    d["LineValue"] = d["Quantity"] * d["Price"]
    d["IsCancelled"] = d["Invoice"].str.upper().str.startswith("C").astype("int8")
    d["SalesValue"] = np.where(d["IsCancelled"] == 0, d["LineValue"], 0.0)
    d["CancelledValue"] = np.where(d["IsCancelled"] == 1, d["LineValue"].abs(), 0.0)
    d["IsProduct"] = (~gan_co_ma_dich_vu(d["StockCode"])).astype("int8")
    d["HasCustomerID"] = d["CustomerID"].notna().astype("int8")
    d["InvoiceDay"] = d["InvoiceDate"].dt.normalize()
    d["YearMonth"] = d["InvoiceDate"].dt.to_period("M").astype(str)
    d["DayOfWeek"] = d["InvoiceDate"].dt.day_of_week.astype("int8")
    d["Hour"] = d["InvoiceDate"].dt.hour.astype("int8")
    d["IsUK"] = (d["Country"] == "United Kingdom").astype("int8")
    return d


def tong_hop_theo_ngay(gd: pd.DataFrame) -> pd.DataFrame:
    """Tổng hợp giao dịch hàng hóa (IsProduct = 1) thành bảng theo ngày có giao dịch.

    Tác giả: [SV2]

    Cột trả về: Date, GrossSales (£ bán), CancelledValue (£ hủy), NetRevenue
    (= GrossSales − CancelledValue), NInvoices (hóa đơn bán), NCancelInvoices,
    NCustomers (khách có mã), CancelRateValue (% = hủy / bán).
    """
    sp = gd[gd["IsProduct"] == 1]
    ngay = sp.groupby("InvoiceDay").agg(
        GrossSales=("SalesValue", "sum"),
        CancelledValue=("CancelledValue", "sum"),
        NInvoices=("Invoice", lambda s: s[~s.str.startswith("C")].nunique()),
        NCancelInvoices=("Invoice", lambda s: s[s.str.startswith("C")].nunique()),
        NCustomers=("CustomerID", "nunique"),
    ).reset_index().rename(columns={"InvoiceDay": "Date"})
    ngay["NetRevenue"] = ngay["GrossSales"] - ngay["CancelledValue"]
    ngay["CancelRateValue"] = np.where(ngay["GrossSales"] > 0,
                                       ngay["CancelledValue"] / ngay["GrossSales"] * 100, np.nan)
    return ngay


# ===========================================================================
# [SV3] – Đặc trưng mô hình, đánh giá và xuất kết quả
# ===========================================================================
def tao_dac_trung_khach(gd: pd.DataFrame, moc: str, ket_thuc: str) -> pd.DataFrame:
    """Tạo bảng một dòng/khách hàng: đặc trưng trước mốc `moc`, nhãn trong [moc, ket_thuc].

    Tác giả: [SV3]

    Chỉ dùng dòng hàng hóa (IsProduct = 1) của khách có mã. Tập khách = những
    người có ít nhất một hóa đơn bán (không hủy) trước `moc`.

    Nhóm A – đặc trưng hành vi mua (KHÔNG dùng thông tin từ tiền tố 'C'):
      Recency, Frequency, Monetary, AvgInvoiceValue, AvgLinesPerInvoice,
      AvgQtyPerLine, NDistinctProducts, TenureDays, ActiveMonths, AvgUnitPrice,
      ShareQ4Sales, IsUK.
    Nhóm B – lịch sử hủy TRƯỚC mốc (hợp lệ về thời gian; chỉ dùng ở mô hình mở rộng):
      PastCancelInvoices, PastCancelRate, PastCancelValueShare.
    Nhãn:
      WillCancel     = 1 nếu khách có ≥1 hóa đơn hủy trong [moc, ket_thuc]
      ActiveAfter    = 1 nếu khách có ≥1 hóa đơn bán trong [moc, ket_thuc] (để phân tích độ nhạy)
    """
    moc, ket_thuc = pd.Timestamp(moc), pd.Timestamp(ket_thuc) + pd.Timedelta(days=1)
    sp = gd[(gd["IsProduct"] == 1) & (gd["HasCustomerID"] == 1)]
    truoc = sp[sp["InvoiceDate"] < moc]
    sau = sp[(sp["InvoiceDate"] >= moc) & (sp["InvoiceDate"] < ket_thuc)]
    ban = truoc[truoc["IsCancelled"] == 0]
    huy = truoc[truoc["IsCancelled"] == 1]

    hd = ban.groupby(["CustomerID", "Invoice"]).agg(gt=("SalesValue", "sum"), so_dong=("StockCode", "size"),
                                                    ngay=("InvoiceDate", "min")).reset_index()
    kh = hd.groupby("CustomerID").agg(
        Recency=("ngay", lambda x: (moc - x.max()).days),
        Frequency=("Invoice", "nunique"),
        Monetary=("gt", "sum"),
        AvgInvoiceValue=("gt", "mean"),
        AvgLinesPerInvoice=("so_dong", "mean"),
        FirstDate=("ngay", "min"),
    )
    kh["TenureDays"] = (moc - kh.pop("FirstDate")).dt.days
    them = ban.groupby("CustomerID").agg(
        AvgQtyPerLine=("Quantity", "mean"),
        NDistinctProducts=("StockCode", "nunique"),
        ActiveMonths=("YearMonth", "nunique"),
        AvgUnitPrice=("Price", "mean"),
        IsUK=("IsUK", "max"),
    )
    q4 = ban[ban["InvoiceDate"].dt.month.isin([10, 11, 12])].groupby("CustomerID")["SalesValue"].sum()
    kh = kh.join(them)
    kh["ShareQ4Sales"] = (q4.reindex(kh.index).fillna(0) / kh["Monetary"]).clip(0, 1)

    # Nhóm B – lịch sử hủy trước mốc
    so_hd_huy = huy.groupby("CustomerID")["Invoice"].nunique()
    gt_huy = huy.groupby("CustomerID")["CancelledValue"].sum()
    kh["PastCancelInvoices"] = so_hd_huy.reindex(kh.index).fillna(0)
    kh["PastCancelRate"] = kh["PastCancelInvoices"] / (kh["PastCancelInvoices"] + kh["Frequency"])
    kh["PastCancelValueShare"] = (gt_huy.reindex(kh.index).fillna(0) / kh["Monetary"]).clip(0, 5)

    # Nhãn
    kh["WillCancel"] = kh.index.isin(sau.loc[sau["IsCancelled"] == 1, "CustomerID"]).astype(int)
    kh["ActiveAfter"] = kh.index.isin(sau.loc[sau["IsCancelled"] == 0, "CustomerID"]).astype(int)
    return kh.reset_index()


def tao_dac_trung_ngay(ngay: pd.DataFrame, ngay_le: pd.Series, cot_muc_tieu: str = "NetRevenue",
                       tam_xa: int = 7, ty_gia: pd.DataFrame | None = None) -> pd.DataFrame:
    """Tạo đặc trưng dự báo doanh thu ngày với tầm xa `tam_xa` ngày, không nhìn trước tương lai.

    Tác giả: [SV3]

    - Chuỗi được đặt trên lịch đầy đủ (ngày không giao dịch = NaN), mọi đặc trưng trễ
      chỉ dùng thông tin tại hoặc trước ngày t − tam_xa (shift ≥ tam_xa).
    - Lag7, Lag14: doanh thu cùng thứ của 1 và 2 tuần trước (thiếu thì thay bằng Roll28).
    - Roll28: trung bình các ngày có giao dịch trong 28 ngày lịch kết thúc ở t − tam_xa.
    - Lịch: DayOfWeek, Month, DaysToChristmas, IsHolidayWindow (±3 ngày quanh ngày lễ
      Anh–xứ Wales từ Nager.Date), DaysFromHoliday (khoảng cách tới ngày lễ gần nhất, tối đa 30),
      Trend (số ngày kể từ đầu chuỗi).
    - Nếu có `ty_gia` (cột Date, GBP_EUR): thêm GBP_EUR_lag (tỷ giá tại t − tam_xa, điền tiến).
    Chỉ giữ các ngày có giao dịch và đủ Lag (bỏ những ngày đầu chuỗi).
    """
    s = ngay.set_index("Date")[cot_muc_tieu].asfreq("D")
    out = pd.DataFrame({"y": s})
    roll = s.shift(tam_xa).rolling(28, min_periods=5).mean()
    out["Roll28"] = roll
    out["Lag7"] = s.shift(tam_xa).fillna(roll) if tam_xa == 7 else s.shift(7 * ((tam_xa + 6) // 7)).fillna(roll)
    out["Lag14"] = s.shift(tam_xa + 7).fillna(roll)
    idx = out.index
    out["DayOfWeek"] = idx.day_of_week
    out["Month"] = idx.month
    xmas = pd.to_datetime([f"{y}-12-25" for y in idx.year])
    dtc = (xmas - idx).days
    out["DaysToChristmas"] = np.where(dtc >= 0, dtc, dtc + 365)
    le = pd.DatetimeIndex(pd.to_datetime(ngay_le)).sort_values()
    kc = np.array([np.min(np.abs((le - d).days)) for d in idx])
    out["DaysFromHoliday"] = np.minimum(kc, 30)
    out["IsHolidayWindow"] = (kc <= 3).astype(int)
    out["Trend"] = (idx - idx[0]).days
    if ty_gia is not None:
        tg = ty_gia.set_index("Date")["GBP_EUR"].asfreq("D").ffill()
        out["GBP_EUR_lag"] = tg.reindex(idx).ffill().shift(tam_xa)
    out = out[out["y"].notna()].dropna()
    out.index.name = "Date"
    return out


def danh_gia_phan_lop(y_that, xac_suat, nguong: float = 0.5, ten: str = "") -> dict:
    """Tính các chỉ số phân lớp cho lớp dương (khách sẽ hủy) tại một ngưỡng xác suất.

    Tác giả: [SV3]

    Trả dict: Mô hình, Ngưỡng, PR-AUC (average precision), ROC-AUC, Precision,
    Recall, F1, TP, FP, FN, TN.
    """
    from sklearn.metrics import (average_precision_score, confusion_matrix, f1_score,
                                 precision_score, recall_score, roc_auc_score)
    y_that = np.asarray(y_that)
    du_doan = (np.asarray(xac_suat) >= nguong).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_that, du_doan, labels=[0, 1]).ravel()
    return {"Mô hình": ten, "Ngưỡng": nguong,
            "PR-AUC": average_precision_score(y_that, xac_suat),
            "ROC-AUC": roc_auc_score(y_that, xac_suat),
            "Precision": precision_score(y_that, du_doan, zero_division=0),
            "Recall": recall_score(y_that, du_doan, zero_division=0),
            "F1": f1_score(y_that, du_doan, zero_division=0),
            "TP": int(tp), "FP": int(fp), "FN": int(fn), "TN": int(tn)}


def danh_gia_hoi_quy(y_that, y_du_bao, ten: str = "") -> dict:
    """Tính MAE, RMSE, R² và MAPE (%) cho mô hình hồi quy doanh thu ngày.

    Tác giả: [SV3]
    """
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    y_that, y_du_bao = np.asarray(y_that, float), np.asarray(y_du_bao, float)
    mape = np.mean(np.abs((y_that - y_du_bao) / np.where(y_that == 0, np.nan, y_that))) * 100
    return {"Mô hình": ten, "MAE": mean_absolute_error(y_that, y_du_bao),
            "RMSE": mean_squared_error(y_that, y_du_bao) ** 0.5,
            "R2": r2_score(y_that, y_du_bao), "MAPE_%": np.nanmean(mape)}


MAU = {"chinh": "#257de0", "phu": "#f47230", "ba": "#00b894", "xam": "#a8b0b9",
       "chu": "#191919", "chu_phu": "#666666", "luoi": "#e7e7e7"}


def dinh_dang_bieu_do() -> dict:
    """Thiết lập kiểu Matplotlib thống nhất cho mọi hình (nền trắng, lưới mảnh, chữ xám đậm).

    Tác giả: [SV3]

    Bảng màu: xanh #257de0 (chuỗi chính), cam #f47230 (chuỗi so sánh/nhấn mạnh),
    xám #a8b0b9 (phần nền). Trả về dict MAU để dùng trong notebook.
    """
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "figure.figsize": (9, 4.5), "figure.dpi": 100, "axes.facecolor": "white",
        "axes.edgecolor": "#c2c2c2", "axes.grid": True, "grid.color": MAU["luoi"], "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold",
        "axes.titlesize": 12, "axes.labelcolor": MAU["chu_phu"], "xtick.color": MAU["chu_phu"],
        "ytick.color": MAU["chu_phu"], "text.color": MAU["chu"], "lines.linewidth": 2,
        "legend.frameon": False, "font.family": "DejaVu Sans",
    })
    return MAU


def luu_hinh(fig, ten_tep: str, thu_muc: str | Path = "outputs/figures", dpi: int = 200) -> Path:
    """Lưu hình Matplotlib ra PNG (để chèn vào báo cáo PDF) và trả đường dẫn.

    Tác giả: [SV3]
    """
    thu_muc = Path(thu_muc)
    thu_muc.mkdir(parents=True, exist_ok=True)
    duong_dan = thu_muc / ten_tep
    fig.savefig(duong_dan, dpi=dpi, bbox_inches="tight")
    return duong_dan


def ngay_hom_nay() -> str:
    """Trả ngày hiện tại dạng YYYY-MM-DD để gắn vào tên tệp dữ liệu thô.

    Tác giả: [SV1]
    """
    return date.today().isoformat()
