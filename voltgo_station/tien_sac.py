"""Tính tiền sạc theo các bậc giá lũy tiến."""

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def _tinh_theo_bac(kwh_con_lai, cac_bac):
    gioi_han, don_gia = cac_bac[0]
    if gioi_han is None or kwh_con_lai <= gioi_han:
        return kwh_con_lai * don_gia
    return gioi_han * don_gia + _tinh_theo_bac(
        kwh_con_lai - gioi_han, cac_bac[1:]
    )


def tien_sac(kwh, bang_gia=BANG_GIA):
    if isinstance(kwh, bool) or not isinstance(kwh, int) or not 1 <= kwh <= 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    if not bang_gia or bang_gia[-1][0] is not None:
        raise ValueError("Bảng giá phải có bậc cuối không giới hạn")
    return _tinh_theo_bac(kwh, bang_gia)


def dinh_dang_tien(so_tien):
    return format(so_tien, ",").replace(",", ".")
