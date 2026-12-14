"""Phần 2 (AI-2): đánh giá các hàm AI ban đầu và cung cấp bản sửa."""
def ai_tong_kwh(ds_phien):
    """Yêu cầu: tổng kWh của mọi phiên."""
    tong = 0
    for phien in ds_phien:
        tong += phien["kwh"]
    return tong


def ai_bo_phien_xong(ds_phien):
    """Hàm AI ban đầu: có lỗi vì xóa phần tử trong lúc duyệt."""
    for phien in ds_phien:
        if phien["trang_thai"] == "xong":
            ds_phien.remove(phien)
    return ds_phien


def ai_dem_luot(ds_bien_so):
    """Đếm số lượt theo thứ tự xuất hiện đầu tiên."""
    ket_qua = []
    for bs in ds_bien_so:
        if bs not in [cap[0] for cap in ket_qua]:
            ket_qua.append((bs, ds_bien_so.count(bs)))
    return ket_qua


def bo_phien_xong(ds_phien):
    """Trả list mới gồm phiên chưa xong, giữ thứ tự, không sửa đầu vào, O(n)."""
    return [phien for phien in ds_phien if phien["trang_thai"] != "xong"]
