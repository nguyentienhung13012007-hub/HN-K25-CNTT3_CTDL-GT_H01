"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng đơn giặt chờ giặt của tiệm CleanPro.

Đơn giặt đến trước được giặt trước. Mỗi phần tử trong hàng là mã đơn giặt (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""



class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def size(self):
        return self._size

    def roi_hang(self, value):
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                # Trường hợp bỏ node đầu hàng
                if previous is None:
                    self.head = current.next

                # Trường hợp bỏ node ở giữa hoặc cuối
                else:
                    previous.next = current.next

                # Nếu bỏ node cuối hàng
                if current == self.tail:
                    self.tail = previous

                self._size -= 1

                # Nếu hàng không còn phần tử
                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False


# TEST
q = LinkedQueue()

q.enqueue("CP001")
q.enqueue("CP002")
q.enqueue("CP003")
q.enqueue("CP004")

print("Ban đầu:", q.to_list())

print("Rời hàng CP002:", q.roi_hang("CP002"))
print("Sau khi rời:", q.to_list())

print("Rời hàng CP001:", q.roi_hang("CP001"))
print("Sau khi rời:", q.to_list())

print("Rời hàng CP004:", q.roi_hang("CP004"))
print("Sau khi rời:", q.to_list())

print("Số đơn còn lại:", q.size())

print("Dequeue:", q.dequeue())
print("Sau dequeue:", q.to_list())
