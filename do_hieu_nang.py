"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Trả list (n, ms_list, ms_linked, ms_deque), làm tròn 1 chữ số."""
    ket_qua = []
    for n in cac_n:
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("n phải là số nguyên không âm")
        ds_list = list(range(n))
        hang_lien_ket = LinkedQueue()
        for gia_tri in range(n):
            hang_lien_ket.enqueue(gia_tri)
        hang_deque = deque(range(n))
        ms_list = timeit.timeit(lambda: _lay_het_list(ds_list), number=1) * 1000
        ms_linked = timeit.timeit(lambda: _lay_het_linked(hang_lien_ket), number=1) * 1000
        ms_deque = timeit.timeit(lambda: _lay_het_deque(hang_deque), number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua


def _lay_het_list(ds):
    while ds:
        ds.pop(0)


def _lay_het_linked(hang):
    while not hang.is_empty():
        hang.dequeue()


def _lay_het_deque(hang):
    while hang:
        hang.popleft()
