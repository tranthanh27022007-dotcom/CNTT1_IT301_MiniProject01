"""Giao diện menu dòng lệnh của VoltGo Station."""

import re
import sys

from ai_thong_ke import bo_phien_xong
from do_hieu_nang import do_goi_het
from lich_sac import LichSac
from tien_sac import dinh_dang_tien, tien_sac
from tram_sac import TramSac, chuan_hoa_bien_so


def _danh_sach(ds):
    return ", ".join(ds) if ds else "trống"


def _in_lich(lich):
    print("Lịch sạc: " + _danh_sach(lich.ds_lich))


def _nhap_bien_so():
    return chuan_hoa_bien_so(input("Biển số: "))


def _xu_ly_chon(chon, tram, lich):
    if chon == "1":
        bien_so_text = input("Biển số: ")
        pin_text = input("Phần trăm pin: ")
        loai, bien_so = tram.xe_den(bien_so_text, pin_text)
        ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
        print("Đã xếp {} vào {}.".format(bien_so, ten_hang))
    elif chon == "2":
        bien_so = tram.goi_xe()
        if bien_so is None:
            print("Không có xe đang chờ.")
        else:
            print("Mời xe {} vào trụ sạc.".format(bien_so))
    elif chon == "3":
        bien_so = _nhap_bien_so()
        if tram.roi_hang(bien_so):
            print("Xe {} đã rời hàng chờ.".format(bien_so))
        else:
            print("Lỗi: Không tìm thấy xe trong hàng chờ")
    elif chon == "4":
        uu_tien, thuong = tram.so_xe_cho()
        print("Ưu tiên ({}): {}".format(uu_tien, _danh_sach(tram.hang_uu_tien.to_list())))
        print("Thường ({}): {}".format(thuong, _danh_sach(tram.hang_thuong.to_list())))
        print("Vừa gọi: {}".format(_danh_sach(list(tram.gan_day))))
    elif chon == "5":
        bien_so = _nhap_bien_so()
        lich.dat_lich(bien_so)
        print("Đã đặt lịch cho {}.".format(bien_so))
        _in_lich(lich)
    elif chon == "6":
        bien_so = _nhap_bien_so()
        if lich.huy_lich(bien_so):
            print("Đã huỷ lịch của {}.".format(bien_so))
        else:
            print("Lỗi: Không có lịch của xe này")
        _in_lich(lich)
    elif chon == "7":
        bien_so = lich.hoan_tac()
        if bien_so is None:
            print("Không có thao tác để hoàn tác.")
        else:
            print("Đã hoàn tác thao tác của {}.".format(bien_so))
        _in_lich(lich)
    elif chon == "8":
        bien_so = lich.lam_lai()
        if bien_so is None:
            print("Không có thao tác để làm lại.")
        else:
            print("Đã làm lại thao tác của {}.".format(bien_so))
        _in_lich(lich)
    elif chon == "9":
        raw_kwh = input("Số kWh: ")
        if not re.fullmatch(r"[+-]?\d+", raw_kwh.strip()):
            raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
        kwh = int(raw_kwh)
        so_tien = tien_sac(kwh)
        print("Tiền sạc {} kWh: {}đ".format(kwh, dinh_dang_tien(so_tien)))
    elif chon == "10":
        print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
        for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
            print("{} | {} | {} | {}".format(n, ms_list, ms_linked, ms_deque))
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")


def main():
    tram = TramSac()
    lich = LichSac()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")
    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        if chon == "0":
            print("Tạm biệt!")
            print()
            return
        try:
            _xu_ly_chon(chon, tram, lich)
        except ValueError as loi:
            print("Lỗi: {}".format(loi))
        print()


if __name__ == "__main__":
    main()
