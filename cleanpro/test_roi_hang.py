
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()

    # Thêm 3 đơn giặt
    q.enqueue("Don1")
    q.enqueue("Don2")
    q.enqueue("Don3")

    # Cho đơn giặt cuối hàng rời hàng
    assert q.roi_hang("Don3") == True

    # Thêm một đơn giặt mới
    q.enqueue("Don4")

    # Kiểm tra thứ tự các đơn còn lại
    assert q.dequeue() == "Don1"
    assert q.dequeue() == "Don2"
    assert q.dequeue() == "Don4"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()

    # Thêm 2 đơn giặt
    q.enqueue("Don1")
    q.enqueue("Don2")

    # Cho đơn giặt đầu hàng rời hàng
    assert q.roi_hang("Don1") == True

    # Kiểm tra đơn giặt tiếp theo
    assert q.dequeue() == "Don2"
