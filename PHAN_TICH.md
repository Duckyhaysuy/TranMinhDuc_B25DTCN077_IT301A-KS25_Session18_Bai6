 1. Input / Output

| Chức năng | Input | Output thường | Bẫy / output lỗi |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | Các đơn được hiển thị theo giờ tăng dần, cùng giờ theo mã | Hàng trống: `Không có đơn chờ`. Việc xem chỉ tạo bản chép đã xếp, không đổi hàng gốc. |
| 2. Nhận đơn | Mã, giờ `HH:MM`, tên món | Thêm vào cuối hàng nhận và in `Đã nhận CHnnn`; khi xem/pha sẽ xếp theo khóa nghiệp vụ | Mã sai: `Lỗi: Mã đơn phải có dạng CH và 3 chữ số`; trùng mã (không phân biệt hoa thường): `Lỗi: Mã đơn đã có: <mã>`; giờ sai/ngoài khoảng: `Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00`; món rỗng: `Lỗi: Tên món không được để trống`. |
| 3. Pha xong sớm nhất | Không có | Gỡ đơn sớm nhất khỏi hàng và in `Mời nhận <mã>: <món> (đặt lúc <giờ>)` | Hàng trống: `Lỗi: Không có đơn chờ`. |
| 4. Đo hai cách xếp | Không có | Ba dòng số đo cho n = 1.000, 2.000, 4.000; mỗi thuật toán nhận cùng một hàng dữ liệu gần xếp | Thời gian đo phụ thuộc máy và tải hệ thống; hàng thực tế không bị thay đổi. |
| 5. Thoát | Lựa chọn `5` | In số đơn còn lại rồi kết thúc | Lựa chọn ngoài 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và menu tiếp tục. |

 2. Luồng chương trình

1. Khởi tạo danh sách mẫu bằng `make_orders()`.
2. In menu và đọc lựa chọn trong vòng lặp.
3. Với xem hàng, gọi `insertion_view` để lấy bản chép đã xếp; với nhận đơn, chuẩn hóa/kiểm tra lần lượt mã, giờ, món rồi mới thêm; với pha, gọi `serve` để lấy và xóa đơn đầu tiên theo thứ tự nghiệp vụ.
4. Chức năng đo gọi riêng hai thuật toán trên cùng danh sách mẫu benchmark và in kích thước list chép.
5. Lỗi dữ liệu được bắt tại thao tác tương ứng, in sau `Lỗi:` rồi tiếp tục vòng lặp. Thoát khi chọn 5.

 3. Số phép so sánh trên hàng gần xếp

Khóa so sánh là `(giờ đặt, mã đơn)`. Insertion sort cần khoảng `n - 1` phép so sánh khi hàng đã xếp. Nếu có một số cố định `k` đơn muộn bị đặt ở đầu, mỗi đơn trong phần lớn hàng phải đi qua tối đa `k` đơn lệch; số so sánh tăng xấp xỉ `(k + 1)n`, tức `O(kn)` và là `O(n)` khi `k` cố định. Với benchmark có 5 đơn muộn ở đầu, số phép so sánh vì vậy tăng gần tuyến tính theo n.

Selection sort luôn tìm phần tử nhỏ nhất trong phần còn lại: chính xác `n(n - 1) / 2` so sánh khóa, bất kể đầu vào đã xếp hay gần xếp. Khi n tăng gấp đôi số so sánh gần gấp bốn lần.

 4. Bảng số đo trên máy của bạn

| n | Insertion (ms) | Selection (ms) | bản chép (byte) |
|---|---|---|---|
| 1.000 | 0.4 | 32.7 | 8.056 |
| 2.000 | 1.1 | 135.7 | 16.056 |
| 4.000 | 2.1 | 548.0 | 32.056 |

`bench(n)` dùng `timeit` (lấy lần nhanh nhất trong ba lần đo) và báo thời gian bằng mili giây. Insertion sort chỉ dịch chuyển qua một số cố định các đơn lệch, nên thường tăng gần tuyến tính; Selection sort kiểm tra mọi cặp ứng viên nên thời gian tăng gần bậc hai. Ở phép đo này, khi n tăng từ 1.000 lên 2.000, Selection tăng khoảng 4,15 lần; thời gian tuyệt đối phụ thuộc tải máy và phiên bản Python.

Phiên bản Python: 3.15.2 (Windows 11, 64-bit).

 5. Bộ nhớ phụ

List chép chứa n tham chiếu có kích thước tăng tuyến tính: trên CPython 64-bit, số đo thường là `56 + 8n` byte (cột list chép tương ứng 8.056, 16.056, 32.056 byte với các kích thước trên). Đây là dung lượng list, không tính tuple và chuỗi mà các tham chiếu trỏ tới. Cả hai hàm xếp tạo list chép; insertion sort và selection sort bản thân chỉ cần `O(1)` bộ nhớ phụ ngoài list đó. Có thể xếp tại chỗ khi quyền sở hữu danh sách cho phép thay đổi thứ tự và cần tránh chi phí list chép; ở đây hàng gốc cần giữ nguyên khi xem và khi so sánh nên dùng bản chép là phù hợp.