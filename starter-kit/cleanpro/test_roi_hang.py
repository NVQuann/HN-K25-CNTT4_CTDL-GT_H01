"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    queue = LinkedQueue()
    queue.enqueue("DG-111")
    queue.enqueue("DG-222")
    queue.enqueue("DG-333")

    assert queue.roi_hang("DG-333") is True
    queue.enqueue("DG-444")

    assert queue.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert queue.size() == 3


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    queue = LinkedQueue()
    queue.enqueue("DG-111")
    queue.enqueue("DG-222")

    assert queue.roi_hang("DG-111") is True
    assert queue.to_list() == ["DG-222"]
    assert queue.dequeue() == "DG-222"
