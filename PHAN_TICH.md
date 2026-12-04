# PHÂN TÍCH VÀ THIẾT KẾ - HIGHLANDS MEMBERSHIP CLI

## 1. Phân tích Input / Output

### Chức năng 1: Xem lịch sử và điểm

- Input: Danh sách hóa đơn.
- Output: Số thứ tự, số tiền từng hóa đơn, tổng điểm và hạng thẻ.
- Trường hợp danh sách rỗng: In `Chưa có hóa đơn nào.`
- Trường hợp thông thường: Hiển thị đầy đủ lịch sử và điểm.

### Chức năng 2: Thêm hóa đơn

- Input: Số tiền hóa đơn.
- Điều kiện: Số nguyên từ 1.000 đến 5.000.000.
- Output: Thêm hóa đơn vào cuối danh sách và thông báo điểm mới.
- Nếu nhập sai: In `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`.

### Chức năng 3: Đếm hóa đơn lớn

- Input: Ngưỡng tiền cần kiểm tra.
- Điều kiện: Số nguyên dương.
- Output: Số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng.
- Nếu nhập sai: In `Lỗi: Ngưỡng phải là số nguyên dương`.
- Nếu danh sách rỗng: Kết quả bằng 0.

### Chức năng 4: Hóa đơn lớn nhất

- Input: Danh sách hóa đơn.
- Output: Hóa đơn có giá trị lớn nhất.
- Nếu danh sách rỗng: In `Chưa có hóa đơn nào.`

### Chức năng 5: Thoát

- Input: Lựa chọn 5.
- Output: `Cảm ơn quý khách. Hẹn gặp lại!`

### Trường hợp nhập menu sai

- Input: Giá trị ngoài 1 đến 5.
- Output: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
- Chương trình tiếp tục hiển thị menu.

---

## 2. Phân tích các hàm đệ quy

### 2.1. Hàm total_points(bills)

- Trường hợp cơ sở: Danh sách rỗng trả về 0.
- Bước đệ quy: Lấy điểm hóa đơn đầu tiên cộng với kết quả của phần còn lại.
- Điều kiện dừng: Mỗi lần gọi hàm, danh sách giảm một phần tử nên cuối cùng sẽ rỗng.

Công thức:

`total_points(bills) = bills[0] // 10000 + total_points(bills[1:])`

### 2.2. Hàm count_big(bills, threshold)

- Trường hợp cơ sở: Danh sách rỗng trả về 0.
- Bước đệ quy: Kiểm tra phần tử đầu tiên có lớn hơn hoặc bằng ngưỡng hay không, sau đó cộng kết quả phần còn lại.
- Điều kiện dừng: Danh sách giảm một phần tử sau mỗi lần gọi.

### 2.3. Hàm largest(bills)

- Trường hợp cơ sở:
  - Danh sách rỗng trả về None.
  - Danh sách có một phần tử trả về chính phần tử đó.
- Bước đệ quy: Tìm phần tử lớn nhất trong phần còn lại rồi so sánh với phần tử đầu tiên.
- Điều kiện dừng: Danh sách giảm dần đến khi còn một phần tử hoặc rỗng.

---

## 3. Chuỗi lời gọi đệ quy

Với:

`total_points([45000, 120000, 59000])`

Chuỗi lời gọi:

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
```

Kết quả: 21 điểm.

---

## 4. Xử lý 5.000 hóa đơn

Nếu một hội viên có 5.000 hóa đơn, các hàm đệ quy có thể gặp lỗi `RecursionError`.

Nguyên nhân: Python giới hạn độ sâu đệ quy mặc định khoảng 1.000 lời gọi. Mỗi lần gọi hàm, chương trình tạo thêm một tầng đệ quy nên 5.000 hóa đơn có thể vượt giới hạn.

Cách xử lý trong hệ thống thực tế: Sử dụng vòng lặp hoặc chia nhỏ dữ liệu để xử lý. Tuy nhiên, bài tập yêu cầu luyện tập đệ quy nên vẫn giữ cách triển khai đệ quy.

---

## 5. Luồng hoạt động chương trình

1. Khởi tạo danh sách hóa đơn mẫu.
2. Hiển thị menu chức năng.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn:
   - Chọn 1: Hiển thị lịch sử và điểm.
   - Chọn 2: Nhập và thêm hóa đơn.
   - Chọn 3: Nhập ngưỡng và đếm hóa đơn lớn.
   - Chọn 4: Tìm hóa đơn lớn nhất.
   - Chọn 5: Kết thúc chương trình.
   - Lựa chọn khác: Thông báo lỗi và hiển thị lại menu.
5. Tiếp tục cho đến khi người dùng chọn thoát.

---

## 6. Kết luận

Chương trình Highlands Membership CLI quản lý lịch sử hóa đơn, tính điểm, xác định hạng thẻ, thêm hóa đơn, đếm hóa đơn lớn và tìm hóa đơn lớn nhất.

Ba hàm tính toán chính được triển khai bằng đệ quy, có trường hợp cơ sở và không làm thay đổi danh sách hóa đơn ban đầu.
