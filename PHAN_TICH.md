# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| 1. Xem danh sách | Không có | Chuỗi danh sách liên kết (`to_text()`) và tổng số chương trình (`Có X chương trình`) | Không có |
| 2. Mở một chương trình | Tên chương trình (chuỗi `str`) | `Đang xem: [tên].` (và `Đã bỏ chương trình cũ nhất: [tên].` nếu vượt quá giới hạn 5) | `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự` |
| 3. Xem tiếp | Không có | `Tiếp tục xem: [tên]` hoặc `Danh sách xem tiếp đang trống.` | Không có |
| 4. Đánh dấu đã xem xong | Tên chương trình (chuỗi `str`) | `Đã xem xong [tên].` | `Lỗi: Không có [tên] trong danh sách xem tiếp` |
| 5. Thoát | Không có | `Hẹn gặp lại trên FPT Play!` và kết thúc chương trình | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách liên kết `shows` thông qua hàm `make_list()` chứa sẵn 4 chương trình ban đầu.
2. Vòng lặp vô hạn (`while True`) hiển thị menu chức năng `show_menu()`.
3. Đọc lựa chọn của người dùng từ bàn phím (`chon`), cắt khoảng trắng hai đầu bằng `.strip()`.
4. Dựa vào giá trị của `chon` ("1", "2", "3", "4", "5" hoặc khác), chương trình phân nhánh xử lý tương ứng:
   - **"1"**: Gọi `shows.to_text()` và `shows.count()` để in danh sách và số lượng.
   - **"2"**: Yêu cầu nhập tên chương trình, gọi `watch(shows, ten_nhap)`. Xử lý ngoại lệ `ValueError` nếu tên không hợp lệ và in thông báo.
   - **"3"**: Gọi `next_show(shows)` để lấy chương trình tiếp theo cần xem ở đầu danh sách (`head`) và in kết quả.
   - **"4"**: Yêu cầu nhập tên chương trình đã xem xong, gọi `finish(shows, ten_nhap)`. Bắt lỗi `ValueError` nếu chương trình không tồn tại trong danh sách.
   - **"5"**: In lời chào và thoát vòng lặp (`break`).
   - **Mặc định**: Thông báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Sơ đồ head, tail

```
Khởi tạo danh sách ban đầu (make_list):
head -> ["Cà phê sáng"] -> ["V-League vòng 5"] -> ["Thời sự 19h"] -> ["Phim tối thứ Bảy"] -> None (tail trỏ vào "Phim tối thứ Bảy")

Khi gọi watch("Thời sự 19h"):
head -> ["Thời sự 19h"] -> ["Cà phê sáng"] -> ["V-League vòng 5"] -> ["Phim tối thứ Bảy"] -> None (cập nhật lại head)

Khi vượt quá MAX_SHOWS (5) (ví dụ thêm chương trình thứ 6):
head -> [Mới] -> [1] -> [2] -> [3] -> [4] -> None (tail bị loại bỏ, tail trỏ về phần tử [4])
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
| -------------- | ------------- | ------- | --------------- |
| `add_first` | Danh sách rỗng (`head is None`) | `head = None, tail = None` | `head` và `tail` cùng trỏ đến `node_moi` (`to_text()` ra `Value -> None`) |
| `add_last` | Danh sách rỗng (`head is None`) | `head = None, tail = None` | `head` và `tail` cùng trỏ đến `node_moi` |
| `remove` | Xóa node duy nhất trong danh sách | `head -> [A] -> None` (head == tail) | `head = None, tail = None`, trả về `True` |
| `remove` | Xóa node cuối (`tail`) | `head -> [A] -> [B] -> None` | Xóa `[B]`, `tail` lùi về trỏ vào `[A]`, `tail.next = None`, trả về `True` |
| `remove` | Không tìm thấy giá trị | `head -> [A] -> [B] -> None` | Trả về `False`, danh sách giữ nguyên |
| `watch` | Tên trùng lặp | Chương trình nằm ở giữa hoặc cuối danh sách | Gỡ node cũ, đưa lên đầu (`head`), không làm tăng tổng số lượng |
| `watch` | Danh sách đạt đúng 5 phần tử và thêm mới | `count() == 5` | Thêm mới vào đầu, cắt bỏ phần tử cuối (`tail.value`), trả về tên phần tử bị loại |

## 5. Big-O

- **`add_first(value)`**: $O(1)$ — Thêm vào đầu danh sách liên kết đơn (cập nhật trực tiếp con trỏ `head`).
- **`add_last(value)`**: $O(1)$ — Thêm vào cuối nhờ duy trì con trỏ `tail`.
- **`count()`**: $O(n)$ — Duyệt qua toàn bộ $n$ node của danh sách để đếm số lượng.
- **`find(value)`**: $O(n)$ — Duyệt tuần tự từ `head` đến hết danh sách để tìm giá trị khớp.
- **`remove(value)`**: $O(n)$ — Tìm kiếm phần tử cần xóa và cập nhật lại liên kết (cần duyệt tối đa $n$ phần tử).
- **`watch(...)`**: $O(n)$ — Thực hiện kiểm tra, tìm kiếm (`find`), thêm (`add_first`), xóa (`remove`), tất cả đều thao tác trên danh sách liên kết với thời gian tuyến tính theo số lượng chương trình tối đa ($MAX\_SHOWS = 5$).
- **`finish(...)`**: $O(n)$ — Gọi phương thức `remove`.
- **`next_show(...)`**: $O(1)$ — Lấy giá trị trực tiếp từ `head`.
