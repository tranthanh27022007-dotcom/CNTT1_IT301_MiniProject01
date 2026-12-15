"""Đo thời gian lấy hết phần tử từ các kiểu hàng đợi."""

from collections import deque
from timeit import timeit

from ctdl import LinkedQueue


def _lay_het_list(ds):
    while ds:
        ds.pop(0)


def _lay_het_linked(hang_doi):
    while not hang_doi.is_empty():
        hang_doi.dequeue()


def _lay_het_deque(hang_doi):
    while hang_doi:
        hang_doi.popleft()


def do_goi_het(cac_n):
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        hang_lien_ket = LinkedQueue()
        hang_deque = deque(range(n))
        for gia_tri in range(n):
            hang_lien_ket.enqueue(gia_tri)
        ms_list = timeit(lambda: _lay_het_list(ds), number=1) * 1000
        ms_linked = timeit(lambda: _lay_het_linked(hang_lien_ket), number=1) * 1000
        ms_deque = timeit(lambda: _lay_het_deque(hang_deque), number=1) * 1000
        ket_qua.append(
            (n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1))
        )
    return ket_qua
