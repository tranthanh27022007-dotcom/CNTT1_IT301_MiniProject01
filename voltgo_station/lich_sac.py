"""Quản lý lịch sạc cùng lịch sử Hoàn tác/Làm lại."""

from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def _xoa_lich_su_lam_lai(self):
        self._lam_lai.clear()

    def dat_lich(self, bien_so):
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._xoa_lich_su_lam_lai()

    def huy_lich(self, bien_so):
        try:
            vi_tri = self.ds_lich.index(bien_so)
        except ValueError:
            return False
        del self.ds_lich[vi_tri]
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._xoa_lich_su_lam_lai()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            bien_so = thao_tac[1]
            self.ds_lich.remove(bien_so)
        else:
            bien_so = thao_tac[1]
            self.ds_lich.insert(thao_tac[2], bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            bien_so = thao_tac[1]
            self.ds_lich.append(bien_so)
            self._lich_su.push(("dat", bien_so))
        else:
            bien_so = thao_tac[1]
            vi_tri = self.ds_lich.index(bien_so)
            del self.ds_lich[vi_tri]
            self._lich_su.push(("huy", bien_so, vi_tri))
        return bien_so
