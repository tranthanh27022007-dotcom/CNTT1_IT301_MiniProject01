"""Nghiệp vụ hàng chờ tại một trạm sạc."""

import re
from collections import deque

from ctdl import LinkedQueue


_MA_BIEN_SO = re.compile(r"^\d{2}[A-Z]-\d{3}\.\d{2}$")


def chuan_hoa_bien_so(bien_so_text):
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper()
    if not _MA_BIEN_SO.fullmatch(bien_so):
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._uu_tien_lien_tiep = 0

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:
            if not isinstance(pin_text, str) or not re.fullmatch(
                r"[+-]?\d+", pin_text.strip()
            ):
                raise ValueError
            pin = int(pin_text)
        except (TypeError, ValueError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100") from None
        if not 0 <= pin <= 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if (
            bien_so in self.hang_uu_tien.to_list()
            or bien_so in self.hang_thuong.to_list()
        ):
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if (
            not self.hang_thuong.is_empty()
            and self._uu_tien_lien_tiep >= 3
        ):
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._uu_tien_lien_tiep += 1
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        else:
            return None
        self.gan_day.append(bien_so)
        return bien_so

    def so_xe_cho(self):
        return self.hang_uu_tien.size(), self.hang_thuong.size()

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)
