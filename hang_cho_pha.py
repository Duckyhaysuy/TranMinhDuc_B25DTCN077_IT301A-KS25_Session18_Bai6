import re
import sys
import timeit


def make_orders():
    """Dữ liệu mẫu 5 đơn, theo thứ tự đến máy."""
    return [
        {"ma": "CH101", "gio": "08:05", "mon": "Cà phê sữa đá"},
        {"ma": "CH102", "gio": "08:07", "mon": "Trà đào"},
        {"ma": "CH104", "gio": "08:06", "mon": "Bạc xỉu"},
        {"ma": "CH103", "gio": "08:07", "mon": "Latte"},
        {"ma": "CH105", "gio": "08:10", "mon": "Cold brew"},
    ]


def khoa_sap_xep(don):
    """Khóa so sánh: giờ đặt trước, cùng giờ thì xét mã đơn."""
    # Giờ dạng HH:MM và mã cùng độ dài nên so sánh chuỗi cho kết quả đúng
    return (don["gio"], don["ma"])


def insertion_sort(orders):
    """Trả về bản chép đã xếp bằng Insertion sort, không sửa list gốc."""
    ban_chep = list(orders)
    for i in range(1, len(ban_chep)):
        don_dang_xet = ban_chep[i]
        khoa = khoa_sap_xep(don_dang_xet)
        j = i - 1
        # Dời các đơn pha sau sang phải để tạo chỗ trống
        while j >= 0 and khoa_sap_xep(ban_chep[j]) > khoa:
            ban_chep[j + 1] = ban_chep[j]
            j -= 1
        ban_chep[j + 1] = don_dang_xet
    return ban_chep


def selection_sort(orders):
    ban_chep = list(orders)
    for i in range(len(ban_chep) - 1):
        vi_tri_nho_nhat = i
        # Tìm đơn cần pha sớm nhất trong phần chưa xếp
        for j in range(i + 1, len(ban_chep)):
            if khoa_sap_xep(ban_chep[j]) < khoa_sap_xep(ban_chep[vi_tri_nho_nhat]):
                vi_tri_nho_nhat = j
        ban_chep[i], ban_chep[vi_tri_nho_nhat] = ban_chep[vi_tri_nho_nhat], ban_chep[i]
    return ban_chep


def format_queue(queue):
    if not queue:
        return "Không có đơn chờ"
    cac_dong = []
    for stt, don in enumerate(insertion_sort(queue), start=1):
        cac_dong.append(f"{stt}. {don['gio']} | {don['ma']} | {don['mon']}")
    return "\n".join(cac_dong)


def chuan_hoa_ma(ma):
    """Kiểm tra mã đơn và trả về dạng in hoa."""
    ma_chuan = ma.strip().upper()
    if not re.fullmatch(r"CH[0-9]{3}", ma_chuan):
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    return ma_chuan


def kiem_tra_gio(gio):
    """Kiểm tra giờ đặt dạng HH:MM, từ 07:00 đến 22:00."""
    gio_chuan = gio.strip()
    dung_dang = re.fullmatch(r"[0-9]{2}:[0-5][0-9]", gio_chuan)
    if not dung_dang or not "07:00" <= gio_chuan <= "22:00":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    return gio_chuan


def nhan_don(queue, ma, gio, mon):
    """Kiểm tra dữ liệu rồi thêm đơn vào cuối hàng. Trả về đơn vừa thêm."""
    ma_chuan = chuan_hoa_ma(ma)
    for don in queue:
        if don["ma"] == ma_chuan:
            raise ValueError(f"Mã đơn đã có: {ma_chuan}")
    gio_chuan = kiem_tra_gio(gio)
    ten_mon = mon.strip()
    if not ten_mon:
        raise ValueError("Tên món không được để trống")

    don_moi = {"ma": ma_chuan, "gio": gio_chuan, "mon": ten_mon}
    queue.append(don_moi)
    return don_moi


def pha_xong(queue):
    """Lấy đơn sớm nhất ra khỏi hàng và trả về đơn đó."""
    if not queue:
        raise ValueError("Không có đơn chờ")
    don_som_nhat = insertion_sort(queue)[0]
    queue.remove(don_som_nhat)
    return don_som_nhat


def tao_don_gan_xep(n):
    """Tạo n đơn gần xếp xong (chỉ khoảng 10 cặp liền nhau bị đảo)."""
    orders = []
    for i in range(n):
        phut = 7 * 60 + i * 900 // n  
        orders.append({
            "ma": f"CH{i:05d}",  
            "gio": f"{phut // 60:02d}:{phut % 60:02d}",
            "mon": "Latte",
        })
    buoc = max(2, n // 10)
    for i in range(0, n - 1, buoc):
        orders[i], orders[i + 1] = orders[i + 1], orders[i]
    return orders


def do_hai_cach(n, so_lan=3):
    """Đo trên cùng một đầu vào."""
    orders = tao_don_gan_xep(n)
    # Hai hàm xếp đều tự chép list, nên lần đo nào cũng nhận đầu vào như nhau
    ms_insertion = timeit.timeit(lambda: insertion_sort(orders), number=so_lan) / so_lan * 1000
    ms_selection = timeit.timeit(lambda: selection_sort(orders), number=so_lan) / so_lan * 1000
    so_byte = sys.getsizeof(list(orders))
    return ms_insertion, ms_selection, so_byte
