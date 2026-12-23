 1. Dữ liệu

- Mỗi đơn: `{"ma", "gio", "mon"}`. Hàng chờ là list giữ thứ tự đơn đến máy.
- Thứ tự pha: khóa `(gio, ma)` tăng dần.
- So sánh chuỗi được vì giờ luôn đủ dạng `HH:MM` và mã luôn dạng `CH` + 3 chữ số.

 2. Input / Output từng chức năng

| Chức năng | Input | Output thường | Trường hợp bẫy |
|---|---|---|---|
| 1. Xem | Hàng chờ | `stt. giờ \| mã \| món` theo thứ tự pha | Hàng trống: `Không có đơn chờ`. CH104 (08:06) đứng trước CH102 (08:07). CH102 đứng trước CH103 (cùng 08:07). Xem không sửa hàng chờ |
| 2. Nhận | Mã, giờ, món | `Đã nhận CH106`, đơn thêm vào cuối hàng | `Lỗi:` kèm một trong các thông báo bên dưới, hàng chờ không đổi |
| 3. Pha xong | Hàng chờ | `Mời nhận <mã>: <món> (đặt lúc <giờ>)`, xóa đơn đó | `Lỗi: Không có đơn chờ` |
| 4. Đo | n = 1000, 2000, 4000 | Bảng thời gian và số byte | Hai cách xếp dùng cùng một đầu vào |
| 5. Thoát | Không | Lời chào, dừng chương trình | Ctrl+C hoặc hết dữ liệu nhập cũng thoát gọn |

Lỗi khi nhận đơn, kiểm tra theo thứ tự (gặp lỗi đầu tiên thì dừng):

1. Mã sai dạng: `Mã đơn phải có dạng CH và 3 chữ số` (`ch106` được đổi thành `CH106`).
2. Mã trùng: `Mã đơn đã có: <mã>`.
3. Giờ sai dạng hoặc ngoài 07:00 đến 22:00: `Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00` (`6:30` sai dạng).
4. Món trống hoặc chỉ có khoảng trắng: `Tên món không được để trống`.

 3. Luồng chương trình

```
hàng_chờ = make_orders()
lặp:
    in menu, đọc lựa chọn
    1: in format_queue(hàng_chờ)
    2: đọc mã, giờ, món -> nhan_don
    3: pha_xong -> in lời mời
    4: với mỗi n: do_hai_cach(n) -> in một dòng
    5: thoát
    khác: báo lỗi
    nếu có ValueError: in "Lỗi: ..." rồi quay lại menu
```

Insertion sort:

```
chép list
với i từ 1 đến n-1:
    x = bản_chép[i]; j = i-1
    khi j >= 0 và khóa(bản_chép[j]) > khóa(x):
        dời bản_chép[j] sang phải; j giảm 1
    đặt x vào vị trí j+1
```

 4. Số phép so sánh trên hàng gần xếp

Gọi d là số cặp đơn bị ngược thứ tự.

- **Insertion:** khoảng n − 1 + d. Mỗi đơn chỉ so 1 lần, thêm 1 lần cho mỗi cặp ngược. Khi d nhỏ thì là O(n).
- **Selection:** luôn là n(n − 1)/2, tức O(n²), dù hàng đã xếp hay chưa.

Đếm trên đúng dữ liệu đo (d = 10):

| n | Insertion | Selection |
|---|---|---|
| 1000 | 1.008 | 499.500 |
| 2000 | 2.008 | 1.999.000 |
| 4000 | 4.008 | 7.998.000 |

(Insertion ít hơn n − 1 + d một lần vì có một đơn được đưa về đầu hàng.)

 5. Kết quả đo

Python 3.13.18. **Hãy chạy chức năng 4 trên máy bạn rồi thay bảng và phiên bản Python bên dưới.**

| n | Insertion (ms) | Selection (ms) | bản chép (byte) |
|---|---|---|---|
| 1000 | 0.2 | 74.6 | 8056 |
| 2000 | 0.4 | 285.0 | 16056 |
| 4000 | 0.7 | 1064.2 | 32056 |

- n gấp đôi thì Insertion tăng khoảng 2 lần (O(n)).
- n gấp đôi thì Selection tăng khoảng 3,7 đến 3,8 lần, gần 4 lần (O(n²)).
- Ở n = 4000, Insertion nhanh hơn hơn 1.000 lần.

Dữ liệu đo dùng mã 5 chữ số vì `CH` + 3 chữ số chỉ có 1.000 mã.

 6. Bộ nhớ phụ

- Bản chép tốn `56 + 8n` byte: 8056, 16056, 32056. Tăng tuyến tính, O(n).
- `sys.getsizeof` chỉ tính list và các tham chiếu (8 byte mỗi phần tử), không tính các dict đơn. Bản chép dùng chung các dict với list gốc.
- **Chép** khi cần giữ nguyên hàng chờ gốc, như chức năng xem hàng chờ.
- **Xếp tại chỗ** (bộ nhớ phụ O(1)) khi không cần thứ tự đến máy nữa, hoặc dữ liệu rất lớn và thiếu bộ nhớ.
