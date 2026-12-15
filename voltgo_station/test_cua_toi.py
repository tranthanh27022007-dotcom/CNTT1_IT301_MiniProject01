"""Kiểm thử biên cho cấu trúc dữ liệu và lịch sạc."""

from ai_thong_ke import bo_phien_xong
from ctdl import LinkedQueue, LinkedStack
from tien_sac import tien_sac
from lich_sac import LichSac
from tram_sac import TramSac


def test_queue_rong_va_loi_dequeue():
    hang = LinkedQueue()
    try:
        hang.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    assert hang.is_empty()
    assert hang.size() == 0


def test_queue_lay_het_roi_them_lai():
    hang = LinkedQueue()
    hang.enqueue("A")
    assert hang.dequeue() == "A"
    assert hang.head is None
    assert hang.tail is None
    hang.enqueue("B")
    assert hang.dequeue() == "B"
    assert hang.is_empty()


def test_queue_roi_dau_giua_cuoi_va_duy_nhat():
    hang = LinkedQueue()
    for gia_tri in ("A", "B", "C", "D"):
        hang.enqueue(gia_tri)
    assert hang.roi_hang("A")
    assert hang.roi_hang("C")
    assert hang.roi_hang("D")
    assert hang.to_list() == ["B"]
    assert hang.head is hang.tail
    assert hang.size() == 1
    assert hang.roi_hang("B")
    assert hang.head is None and hang.tail is None
    assert not hang.roi_hang("khong-co")


def test_stack_rong_clear_va_push_sau_clear():
    ngan = LinkedStack()
    for ham in (ngan.pop, ngan.peek):
        try:
            ham()
            assert False
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    ngan.push(1)
    ngan.push(2)
    assert ngan.peek() == 2
    assert ngan.pop() == 2
    ngan.clear()
    assert ngan.size() == 0
    ngan.push(3)
    assert ngan.pop() == 3


def test_lich_dat_huy_va_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.huy_lich("A")
    assert lich.ds_lich == ["B"]
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"]


def test_huy_lich_hoan_tac_giu_dung_vi_tri():
    lich = LichSac()
    for bien_so in ("A", "B", "C"):
        lich.dat_lich(bien_so)
    assert lich.huy_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_thao_tac_moi_xoa_lich_cho_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_trung_va_huy_khong_ton_tai():
    lich = LichSac()
    lich.dat_lich("A")
    try:
        lich.dat_lich("A")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert not lich.huy_lich("B")


def test_xe_den_chuan_hoa_phan_loai_va_trung_khong_lam_doi_hang():
    tram = TramSac()
    assert tram.xe_den("51k-123.45", "19") == ("uu_tien", "51K-123.45")
    try:
        tram.xe_den("51K-123.45", "20")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có trong hàng chờ"
    assert tram.hang_uu_tien.to_list() == ["51K-123.45"]
    assert tram.xe_den("30A-456.78", "20") == ("thuong", "30A-456.78")


def test_goi_xe_fairness_va_lich_su_gan_day():
    tram = TramSac()
    for bien_so in ("51K-000.01", "51K-000.02", "51K-000.03", "51K-000.04"):
        tram.xe_den(bien_so, "10")
    for bien_so in ("30A-000.01", "30A-000.02"):
        tram.xe_den(bien_so, "50")
    assert [
        tram.goi_xe() for _ in range(6)
    ] == [
        "51K-000.01",
        "51K-000.02",
        "51K-000.03",
        "30A-000.01",
        "51K-000.04",
        "30A-000.02",
    ]
    assert len(tram.gan_day) == 5
    assert list(tram.gan_day) == [
        "51K-000.02",
        "51K-000.03",
        "30A-000.01",
        "51K-000.04",
        "30A-000.02",
    ]


def test_tien_sac_bac_mac_dinh_va_bang_gia_tuy_chinh():
    assert tien_sac(35) == 137500
    assert tien_sac(5, [(3, 10), (None, 20)]) == 70


def test_bo_phien_xong_giu_thu_tu_va_khong_sua_dau_vao():
    cac_phien = [
        {"trang_thai": "xong", "id": 1},
        {"trang_thai": "dang_sac", "id": 2},
        {"trang_thai": "cho", "id": 3},
    ]
    ban_sao = list(cac_phien)
    ket_qua = bo_phien_xong(cac_phien)
    assert ket_qua == cac_phien[1:]
    assert ket_qua is not cac_phien
    assert cac_phien == ban_sao
