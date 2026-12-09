# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

Danh sách: `ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`. Trước vòng lặp: `total = 0`, `current = ZM001`.

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp dừng khi `current` ở node `ZM004` (vì `ZM004.next` là `None`, nên điều kiện `current.next is not None` sai). Node `ZM004` **chưa được đếm**, vì vậy `count()` chỉ trả về 3 thay vì 4.

## 2. Điều kiện đúng của vòng while trong count

Đổi `while current.next is not None:` thành `while current is not None:` để node cuối (`ZM004`) vẫn được vào vòng lặp và đếm thêm 1, sau đó `current` chuyển thành `None` rồi vòng lặp mới dừng.

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

- Với danh sách rỗng `empty`, `self.head` là `None` nên `current` cũng là `None`. Khi kiểm tra `while current.next is not None:`, Python truy cập `.next` trên `None`, mà `None` không có thuộc tính `next` nên báo lỗi `AttributeError: 'NoneType' object has no attribute 'next'`.
- Sau khi sửa điều kiện thành `while current is not None:`, lỗi này **không còn nữa**. Khi `current` là `None`, điều kiện sai ngay từ đầu, không truy cập `current.next` và hàm trả về `0`.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

- Trong `find` cũ, biến `self.head` bị dời trực tiếp sau mỗi vòng lặp (`self.head = self.head.next`).
- Sau lệnh `find("ZM003")`, `self.head` đã bị dời từ `ZM001` sang `ZM002` rồi sang `ZM003`, gặp đúng `ZM003` thì dừng và trả về 2. Do đó `self.head` lúc này đang trỏ tới node `ZM003`.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

- **Không còn cách nào đi tới được**, vì danh sách liên kết đơn chỉ đi một chiều theo con trỏ `next` và `self.head` là lối vào duy nhất đã bị dời sang `ZM003`.
- Vì không còn biến nào tham chiếu tới `ZM001` (và kéo theo `ZM002`), hai node này sẽ bị Python tự động thu hồi (giải phóng khỏi bộ nhớ).

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

- Do lần gọi `find("ZM003")` trước đó đã dời `self.head` tới `ZM003`, nên khi gọi `find("ZM999")` danh sách chỉ còn 2 node là `ZM003 -> ZM004 -> None`.
- Vòng lặp đi qua 2 node đó (không khớp `"ZM999"`), tăng `position` từ 0 lên 1 rồi lên 2, đến `None` thì thoát vòng lặp. Cuối hàm code cũ lại viết `return position` nên trả về `2` (đồng thời đẩy `self.head` về `None` làm mất hết danh sách).
- Khi không tìm thấy, `find` phải trả về `None`.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head
    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1
    return None
```

## 8. Big-O thời gian của count và find, kèm lý do

- `count()`: **O(n)** vì không lưu sẵn số phần tử, phải duyệt lần lượt từ `head` đến `None` qua toàn bộ `n` node để đếm.
- `find(code)`: **O(n)** vì danh sách liên kết không truy cập thẳng theo chỉ số được mà phải đi tuần tự từ `head` qua từng node để so sánh; trường hợp xấu nhất (bài ở cuối danh sách hoặc không tồn tại) phải xét hết cả `n` node.
