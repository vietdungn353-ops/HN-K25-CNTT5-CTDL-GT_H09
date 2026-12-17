"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách tiêm chờ tiêm của trung tâm VaxPoint.

Khách tiêm đến trước được tiêm trước. Mỗi phần tử trong hàng là mã tiêm chủng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (khách tiêm sắp được tiêm)
        self.tail = None    # node cuối hàng (khách tiêm vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        new_node = Node(value=value)
        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        flag = self.head
        self.head = self.head.next
        return flag.value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Khách tiêm có mã tiêm chủng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        prev = None
        curr = self.head

        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                    if self.head is None:
                        self.tail = None
                else:
                    prev.next = curr.next
                    if curr is self.tail:
                        self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next

        return False
