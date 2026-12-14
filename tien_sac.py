"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền theo bảng bậc thang bằng đệ quy trên danh sách các bậc."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")
    if not isinstance(bang_gia, (list, tuple)) or not bang_gia:
        if kwh == 0:
            return 0
        raise ValueError("Bảng giá không hợp lệ")

    def tinh_con_lai(con_lai, bac):
        if con_lai == 0:
            return 0
        if bac >= len(bang_gia):
            raise ValueError("Bảng giá không có bậc cuối không giới hạn")
        gioi_han, don_gia = bang_gia[bac]
        if gioi_han is None:
            return con_lai * don_gia
        if not isinstance(gioi_han, int) or gioi_han <= 0:
            raise ValueError("Bảng giá không hợp lệ")
        dung_bac = min(con_lai, gioi_han)
        return dung_bac * don_gia + tinh_con_lai(con_lai - dung_bac, bac + 1)

    return tinh_con_lai(kwh, 0)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + "đ"
