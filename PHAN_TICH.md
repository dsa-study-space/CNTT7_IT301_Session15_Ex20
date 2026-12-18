# Phân tích và thiết kế: xếp chuỗi đơn chờ đóng gói

## 1. Input / Output của sort_by_time

- **Input:** Danh sách liên kết đơn `OrderChain` hiện tại (`self.head`, `self.tail`, `self.size`), mỗi `Node` chứa `code: str`, `minutes: int`, `next: Node | None`.
- **Output:** Trả về `int` là **số phép so sánh** thời gian (`minutes`) giữa hai nút; đồng thời cập nhật lại liên kết `next` giữa các nút hiện có (không tạo nút mới, không dùng `list`) và cập nhật `self.head`, `self.tail` đúng theo thứ tự `minutes` tăng dần.
- **Trường hợp thường & các bẫy:**
  - *Bẫy 1 (cùng thời gian hẹn):* Nút nhận trước đứng trước (tính ổn định).
  - *Bẫy 2 (`tail` sau khi xếp):* `self.tail` trỏ đúng nút cuối cùng sau khi xếp và `self.tail.next is None`; gọi `add()` sau đó nối đúng vào cuối chuỗi.
  - *Bẫy 3 (không tạo nút mới):* Tập `id(node)` trước và sau khi xếp trùng khớp hoàn toàn, `self.size` không đổi.
  - *Bẫy 4 (rỗng, 1 nút, đã xếp):* Rỗng hoặc 1 nút trả về `0` phép so sánh (`head`, `tail` giữ nguyên); chuỗi đã xếp $n$ nút trả về đúng $n - 1$ phép so sánh.
  - *Bẫy 5 (3.001 nút gần xếp xong):* Hoàn thành dưới 0,5 giây và dưới 10.000 phép so sánh.

## 2. Insertion sort trên danh sách liên kết: giải thuật từng bước và lưu đồ

- Trên mảng (`list`), Insertion Sort dịch các phần tử lớn hơn sang phải rồi đặt `key` vào ô trống. Trên **danh sách liên kết đơn** không đi lùi được, thao tác này trở thành:
  1. Giữ con trỏ `sorted_tail` là nút cuối của đoạn đã xếp.
  2. Nếu `cur.minutes >= sorted_tail.minutes`, `cur` đã đứng đúng chỗ -> chỉ cần tiến `sorted_tail = cur`.
  3. Nếu `cur.minutes < sorted_tail.minutes`, **tách `cur` ra khỏi chuỗi** (`sorted_tail.next = cur.next`), rồi **duyệt xuôi từ `self.head`** tìm vị trí thích hợp và **nối lại con trỏ `next`** để chèn `cur` vào trước `self.head` hoặc sau `prev` (sao cho `prev.next.minutes > cur.minutes`).
- **Giải thuật từng bước:**
  - **B1:** Nếu `self.head is None` hoặc `self.head.next is None`, trả về `0`.
  - **B2:** Khởi tạo `comparisons = 0`, `sorted_tail = self.head`, `cur = sorted_tail.next`.
  - **B3:** Trong khi `cur is not None`:
    - Lưu `nxt = cur.next`. Tăng `comparisons += 1`.
    - Nếu `cur.minutes >= sorted_tail.minutes`: cập nhật `sorted_tail = cur`.
    - Ngược lại: tách `cur` (`sorted_tail.next = nxt`). Tăng `comparisons += 1`:
      - Nếu `cur.minutes < self.head.minutes`: chèn đầu (`cur.next = self.head`, `self.head = cur`).
      - Ngược lại: duyệt `prev` từ `self.head` trong khi `prev.next is not nxt`, mỗi bước tăng `comparisons += 1`, dừng nếu `prev.next.minutes > cur.minutes`; chèn `cur` sau `prev` (`cur.next = prev.next`, `prev.next = cur`).
    - Cập nhật `cur = nxt`.
  - **B4:** Cập nhật `self.tail = sorted_tail`, `self.tail.next = None`, trả về `comparisons`.
- **Lưu đồ:**

```mermaid
flowchart TD
    Start(["Bắt đầu sort_by_time()"]) --> Empty{"head == None hoặc head.next == None?"}
    Empty -- Đúng --> Ret0(["Trả về 0"])
    Empty -- Sai --> Init["comparisons = 0, sorted_tail = head, cur = sorted_tail.next"]
    Init --> Loop{"cur != None?"}
    Loop -- Sai --> SetTail["tail = sorted_tail, tail.next = None"] --> Ret(["Trả về comparisons"])
    Loop -- Đúng --> CmpTail{"cur.minutes >= sorted_tail.minutes?"}
    CmpTail -- Đúng --> AdvTail["sorted_tail = cur"] --> NextCur["cur = nxt"] --> Loop
    CmpTail -- Sai --> Detach["sorted_tail.next = nxt"] --> CmpHead{"cur.minutes < head.minutes?"}
    CmpHead -- Đúng --> InsHead["cur.next = head, head = cur"] --> NextCur
    CmpHead -- Sai --> FindPrev["Duyệt prev từ head tới khi prev.next.minutes > cur.minutes"] --> InsPrev["cur.next = prev.next, prev.next = cur"] --> NextCur
```

## 3. Đạt n − 1 phép so sánh với chuỗi đã xếp

- Nếu mỗi lần chèn luôn duyệt từ `self.head` đến vị trí của `cur`, với chuỗi đã xếp $n$ nút, nút thứ $k$ ($k = 1 \dots n-1$) phải đi qua $k$ nút trước đó -> tổng số phép so sánh là $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ ($O(n^2)$).
- Để đạt đúng **$n - 1$ phép so sánh**, ta lưu `sorted_tail` và **kiểm tra `cur.minutes >= sorted_tail.minutes` trước**. Khi chuỗi đã xếp, điều kiện này luôn đúng ngay ở phép so sánh đầu tiên, nên không cần duyệt từ `self.head`.

## 4. Chạy tay ví dụ

Ví dụ: `LZ101 (30)`, `LZ102 (10)`, `LZ103 (45)`, `LZ104 (10)`, `LZ105 (20)`.

| Nút lấy ra | Chuỗi đã xếp sau bước | Số phép so sánh |
|---|---|---|
| Khởi tạo (`LZ101 (30)`) | `LZ101 (30)` | 0 |
| `LZ102 (10)` | `LZ102 (10) -> LZ101 (30)` (so với `sorted_tail` 30: nhỏ hơn; so với `head` 30: nhỏ hơn -> chèn đầu) | 2 |
| `LZ103 (45)` | `LZ102 (10) -> LZ101 (30) -> LZ103 (45)` (so với `sorted_tail` 30: lớn hơn -> giữ cuối) | 1 |
| `LZ104 (10)` | `LZ102 (10) -> LZ104 (10) -> LZ101 (30) -> LZ103 (45)` (so với `sorted_tail` 45: nhỏ hơn; so với `head` 10: không nhỏ hơn; so với `LZ101 (30)`: lớn hơn 10 -> chèn sau `LZ102`) | 3 |
| `LZ105 (20)` | `LZ102 (10) -> LZ104 (10) -> LZ105 (20) -> LZ101 (30) -> LZ103 (45)` (so với `sorted_tail` 45: nhỏ hơn; so với `head` 10: không nhỏ hơn; so với `LZ104 (10)`: không lớn hơn; so với `LZ101 (30)`: lớn hơn 20 -> chèn sau `LZ104`) | 4 |
| **Tổng** | `LZ102 -> LZ104 -> LZ105 -> LZ101 -> LZ103` | **10 phép** |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` (rỗng) | `0` phép, `head=None`, `tail=None` | `0 [] None` (Đạt) |
| `[("A", 1)]` (1 nút) | `0` phép, `tail is head` | `0`, `tail is head` (Đạt) |
| `[("A", 1), ("B", 2), ("C", 3), ("D", 4)]` | `3` phép so sánh | `3` phép so sánh (Đạt) |
| `[("A", 30), ("B", 10), ("C", 45), ("D", 10), ("E", 20)]` | `B(10)->D(10)->E(20)->A(30)->C(45)` | Khớp hoàn toàn (Đạt) |
| `[("A", 30), ("B", 50), ("C", 10)]` rồi `add("D", 5)` | `tail` là `B`, sau `add("D", 5)` cuối là `D` | Khớp hoàn toàn (Đạt) |
| 3.000 nút đã xếp + `("LZ9999", 1500)` | `< 0.5s` và `< 10.000` phép so sánh | `4501` phép, `< 0.01s` (Đạt) |

## 6. Độ phức tạp

- **Thời gian:**
  - Tốt nhất: $O(n)$ (chuỗi đã xếp tốn đúng $n - 1$ phép so sánh; chuỗi gần xếp tốn gần $O(n)$).
  - Xấu nhất: $O(n^2)$ (chuỗi xếp ngược hoàn toàn).
- **Bộ nhớ phụ:** $O(1)$ (chỉ dùng một số biến con trỏ `sorted_tail`, `cur`, `nxt`, `prev`).

## 7. Nghiên cứu mở rộng

- **Thuật toán thực tế cho danh sách liên kết:** Trong thực tế (và sẽ học ở Session 17), **Merge Sort** là thuật toán chuẩn để sắp xếp danh sách liên kết vì đạt $O(n \log n)$ trong mọi trường hợp, không cần truy cập ngẫu nhiên theo chỉ số (chỉ cần tìm điểm giữa bằng 2 con trỏ nhanh/chậm rồi trộn 2 nửa bằng cách nối lại `next`). Các thuật toán như Quick Sort hay Heap Sort ít được dùng cho danh sách liên kết đơn vì phụ thuộc vào truy cập chỉ số $O(1)$ hoặc duyệt ngược.
- **Kết quả đo thực nghiệm (`nghien_cuu.py` trên Python 3.11.9, Windows 10):**
  - *3.000 nút gần xếp xong:* nối lại nút = **1.54 ms** | chép ra list + `sorted()` = **1.31 ms**.
  - *3.000 nút xáo trộn (seed 42):* nối lại nút = **247.99 ms** | chép ra list + `sorted()` = **1.93 ms**.
- **Bộ nhớ phụ:** Cách nối lại nút tốn $O(1)$ bộ nhớ phụ; cách chép ra `list` tốn $O(n)$ bộ nhớ phụ cho mảng con trỏ `nodes` (và Timsort của Python cũng cần thêm $O(n)$ bộ nhớ tạm).
- **Kết luận gửi nhóm:**
  - **Giữ cách nối lại nút** khi hệ thống bị giới hạn bộ nhớ ($O(1)$), cấm tạo cấu trúc dữ liệu phụ, và dữ liệu đầu vào phần lớn **gần như đã xếp xong** (như chuỗi đơn chờ đóng gói ở kho Lazada).
  - **Chấp nhận chép ra `list` + `sorted()`** khi dữ liệu thường xuyên **xáo trộn hoàn toàn** với kích thước lớn (hàng nghìn nút trở lên) và hệ thống cho phép tốn $O(n)$ bộ nhớ phụ để đổi lấy tốc độ $O(n \log n)$ ổn định (~1.93 ms so với ~248 ms).

Nguồn đã đọc:
- GeeksforGeeks — *Merge Sort for Linked List* & *Insertion Sort for Singly Linked List*.
- Python Documentation — *Sorting HOW TO* (Timsort complexity & stability).
