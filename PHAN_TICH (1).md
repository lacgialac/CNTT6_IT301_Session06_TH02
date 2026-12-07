# Phân tích và thiết kế - CGV Seat Map CLI

## 1. Input / Output từng chức năng

Sơ đồ phòng là list các hàng, mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Phòng mẫu có 5 hàng, 10 ghế mỗi hàng, đã đặt A3, A4, C5, C6, C7, E1.

| Chức năng | Input | Output thường | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem sơ đồ ghế | Không | Sơ đồ ghế, dòng Còn trống <a>/<n> ghế | Không có |
| 2. Đặt ghế | Tên ghế như C5 (chữ thường được) | Đã đặt ghế C5. | 5B, CC5, chuỗi rỗng: Lỗi: Ghế không hợp lệ. F1, A11, A0: Lỗi: Ghế ngoài phòng chiếu. Ghế đã đặt: Lỗi: Ghế <ghế> đã có người đặt |
| 3. Hủy ghế | Tên ghế | Đã hủy ghế C5. | Sai tên: hai lỗi như trên. Ghế còn trống: Lỗi: Ghế <ghế> chưa được đặt |
| 4. Tìm ghế ngồi cùng nhau | Số người k từ 1 đến 10 | Gợi ý: <ghế đầu> đến <ghế cuối> | Không đủ: Không còn đủ ghế liền nhau. k ngoài 1 đến 10 hoặc không phải số: Lỗi: Số người phải là số nguyên từ 1 đến 10 |
| 5. Thoát | Không | Kết thúc chương trình | Không có |

Menu chính nhập sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi quay lại menu.

Các trường hợp khối ghế ở biên:
- Khối đúng bằng cả hàng: 10 người, hàng B còn trống hết, gợi ý B1 đến B10.
- Khối nằm cuối hàng: hàng chỉ còn 3 ghế trống ở cuối, 3 người thì gợi ý ghế thứ 8 đến ghế thứ 10 của hàng đó.
- Không đủ ghế liền nhau: không hàng nào có k ô trống liên tiếp, in Không còn đủ ghế liền nhau.

## 2. Luồng chương trình

1. Tạo phòng mẫu bằng make_sample_hall().
2. Lặp: in menu, đọc lựa chọn.
3. Lựa chọn 1: in sơ đồ và số ghế trống.
4. Lựa chọn 2 hoặc 3: đọc tên ghế, parse_seat đổi thành (hàng, ghế), gọi book hoặc cancel, in kết quả.
5. Lựa chọn 4: đọc số người, parse_people kiểm tra, gọi find_block, in gợi ý hoặc báo không đủ.
6. Lựa chọn 5 thì thoát. Lựa chọn khác thì báo không hợp lệ.
7. Mọi ValueError được bắt, in Lỗi: <thông báo>, rồi quay lại menu.

Hàm nghiệp vụ trong ghe_cgv.py không dùng input() và print().

find_block duyệt từng hàng một lượt: đếm số ô trống liên tiếp, gặp ô đã đặt thì đếm lại từ 0, khi đếm đạt k thì trả về ghế đầu và ghế cuối của khối. Hàng A duyệt trước, trong hàng đi từ trái sang phải, nên khối đầu tiên tìm được cũng là khối đứng đầu theo thứ tự đó.

## 3. Sơ đồ tham chiếu

Cách tạo cũ: `[["."] * 3] * 2`

Phép nhân list ngoài sao chép tham chiếu, không tạo list mới. List ngoài có 2 ô, cả 2 ô trỏ tới cùng 1 list hàng:

```
hall
+-----+
| ô 0 |----\
+-----+     \
| ô 1 |------> [ ".", ".", "." ]   (một list hàng duy nhất)
+-----+     /
```

Kiểm chứng: hall[0] is hall[1] cho True. Đặt một ghế ở hàng A là sửa list hàng dùng chung, nên các hàng B, C, D, E đều đổi theo.

Cách tạo dùng: `[[FREE] * cols for _ in range(rows)]`

Mỗi lượt của biểu thức tạo một list hàng mới. List ngoài có `rows` ô, mỗi ô trỏ tới một list hàng riêng:

```
hall
+-----+
| ô 0 |------> [ ".", ".", "." ]
+-----+
| ô 1 |------> [ ".", ".", "." ]
+-----+
```

Kiểm chứng: hall[0] is hall[1] cho False. Phép nhân `[FREE] * cols` ở trong vẫn an toàn vì phần tử là chuỗi "." bất biến, không có thao tác sửa tại chỗ.

## 4. Công thức đổi tên ghế và Big-O

Tên ghế gồm một chữ cái và một số. Với tên ghế đã đổi sang chữ hoa:

- chỉ số hàng = ord(chữ cái) - ord("A")
- chỉ số ghế = số - 1

Ví dụ C5: hàng = ord("C") - ord("A") = 2, ghế = 5 - 1 = 4, tức hall[2][4]. Ngược lại, hàng 2 ghế 4 là chữ cái chr(ord("A") + 2) = "C" và số 4 + 1 = 5.

Hàng là chữ cái từ A, số ghế đếm từ 1. Chỉ số hàng không nhỏ hơn số hàng, hoặc chỉ số ghế ngoài khoảng 0 đến số ghế trừ 1, là ghế ngoài phòng chiếu. Chuỗi không gồm một chữ cái ASCII theo sau bởi chữ số là ghế không hợp lệ.

Với R hàng, C ghế mỗi hàng:

| Thao tác | Big-O | Lý do |
|---|---|---|
| Đặt ghế (book) | O(1) | Truy cập hall[hàng][ghế] theo chỉ số, một phép gán |
| Hủy ghế (cancel) | O(1) | Giống đặt ghế |
| Đếm ghế trống (free_count) | O(R * C) | Đếm ô trống trong từng hàng, tổng cộng duyệt mọi ô |
| Tìm khối ghế (find_block) | O(R * C) | Mỗi hàng duyệt một lượt, mỗi ô xét đúng một lần |
