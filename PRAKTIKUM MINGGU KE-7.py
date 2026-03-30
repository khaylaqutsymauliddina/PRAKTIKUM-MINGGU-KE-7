class DigitNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class BigNumber:
    def __init__(self):
        self.head = None

    def from_string(self, num_str):
        for ch in reversed(num_str):
            self.insert_tail(int(ch))

    def insert_tail(self, digit):
        node = DigitNode(digit)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node

    def display(self):
        cur = self.head
        result = []
        while cur:
            result.append(str(cur.value))
            cur = cur.next
        return ''.join(result[::-1])


# =========================
# OPERASI BIG INTEGER
# =========================

def sum_big(num1, num2):
    p1 = num1.head
    p2 = num2.head
    carry = 0

    hasil = BigNumber()

    while p1 or p2 or carry:
        d1 = p1.value if p1 else 0
        d2 = p2.value if p2 else 0

        total = d1 + d2 + carry
        carry = total // 10

        hasil.insert_tail(total % 10)

        if p1:
            p1 = p1.next
        if p2:
            p2 = p2.next

    return hasil


def minus_big(num1, num2):
    p1 = num1.head
    p2 = num2.head
    borrow = 0

    hasil = BigNumber()

    while p1:
        d1 = p1.value - borrow
        d2 = p2.value if p2 else 0

        if d1 < d2:
            d1 += 10
            borrow = 1
        else:
            borrow = 0

        hasil.insert_tail(d1 - d2)

        p1 = p1.next
        if p2:
            p2 = p2.next

    return hasil


def multiply_big(num1, num2):
    n1 = int(num1.display())
    n2 = int(num2.display())

    hasil = BigNumber()
    hasil.from_string(str(n1 * n2))

    return hasil


# =========================
# MAIN PROGRAM
# =========================

if __name__ == "__main__":
    a = BigNumber()
    b = BigNumber()

    a.from_string("1234")
    b.from_string("567")

    print("A =", a.display())
    print("B =", b.display())

    print("Tambah =", sum_big(a, b).display())
    print("Kurang =", minus_big(a, b).display())
    print("Kali =", multiply_big(a, b).display())