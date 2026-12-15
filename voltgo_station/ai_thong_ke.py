"""Tiện ích lọc phiên và dữ liệu thử cho phần thống kê cuối ngày."""


def bo_phien_xong(ds_phien):
    return [phien for phien in ds_phien if phien.get("trang_thai") != "xong"]


def du_lieu_thu():
    return [
        {"bien_so": "51K-123.45", "trang_thai": "xong", "kwh": 12},
        {"bien_so": "30A-456.78", "trang_thai": "dang_sac", "kwh": 8},
        {"bien_so": "43B-111.22", "trang_thai": "cho", "kwh": 0},
    ]
