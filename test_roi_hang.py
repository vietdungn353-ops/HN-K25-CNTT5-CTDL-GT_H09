"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VC01")
    q.enqueue("VC02")
    q.enqueue("VC03")

    assert q.roi_hang("VC03") is True
    assert q.to_list() == ["VC01", "VC02"]

    q.enqueue("VC04")
    assert q.to_list() == ["VC01", "VC02", "VC04"]


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VC01")
    q.enqueue("VC02")

    assert q.roi_hang("VC01") is True
    assert q.to_list() == ["VC02"]
    assert q.dequeue() == "VC02"
