"""Nghiên cứu mở rộng: so sánh Insertion Sort nối lại nút với chép ra list rồi sorted()."""

import random
import timeit
from chuoi_don import OrderChain


def sort_via_list(chain):
    """Chép các nút ra list, dùng sorted(..., key=...) rồi nối lại."""
    if chain.head is None or chain.head.next is None:
        return
    nodes = []
    cur = chain.head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next
    nodes = sorted(nodes, key=lambda node: node.minutes)
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    nodes[-1].next = None
    chain.head = nodes[0]
    chain.tail = nodes[-1]


def build_nearly_sorted(n=3000):
    pairs = [(f"LZ{k:04d}", k) for k in range(n)]
    pairs.append(("LZ9999", n // 2))
    return pairs


def build_shuffled(n=3000, seed=42):
    pairs = [(f"LZ{k:04d}", k) for k in range(n)]
    rng = random.Random(seed)
    rng.shuffle(pairs)
    return pairs


def make_chain(pairs):
    chain = OrderChain()
    for code, minutes in pairs:
        chain.add(code, minutes)
    return chain


def measure(label, pairs, repeats=5):
    t_linked = timeit.timeit(lambda: make_chain(pairs).sort_by_time(), number=repeats) / repeats * 1000
    t_list = timeit.timeit(lambda: sort_via_list(make_chain(pairs)), number=repeats) / repeats * 1000
    print(f"{label}: nối lại nút = {t_linked:.2f} ms | chép ra list + sorted() = {t_list:.2f} ms")


if __name__ == "__main__":
    measure("3.000 nút gần xếp xong", build_nearly_sorted(3000))
    measure("3.000 nút xáo trộn (seed 42)", build_shuffled(3000))
