import platform

from hang_cho_pha import (
    do_hai_cach,
    format_queue,
    make_orders,
    nhan_don,
    pha_xong,
)

MENU = """===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====
1. Xem hàng chờ
2. Nhận đơn
3. Pha xong đơn sớm nhất
4. Đo hai cách xếp
5. Thoát"""


def xu_ly_nhan_don(queue):
    ma = input("Mã đơn: ")
    gio = input("Giờ đặt (HH:MM): ")
    mon = input("Món: ")
    don = nhan_don(queue, ma, gio, mon)
    print(f"Đã nhận {don['ma']}")


def xu_ly_pha_xong(queue):
    """Pha xong đơn sớm nhất và gọi khách nhận."""
    don = pha_xong(queue)
    print(f"Mời nhận {don['ma']}: {don['mon']} (đặt lúc {don['gio']})")


def xu_ly_do():
    """In bảng số đo của hai cách xếp."""
    print(f"Python {platform.python_version()}")
    print("n | Insertion (ms) | Selection (ms) | bản chép (byte)")
    for n in (1000, 2000, 4000):
        ms_insertion, ms_selection, so_byte = do_hai_cach(n)
        print(f"{n} | {ms_insertion:.1f} | {ms_selection:.1f} | {so_byte}")


def main():
    queue = make_orders()
    while True:
        print(MENU)
        try:
            lua_chon = input("Chọn chức năng (1-5): ").strip()
            if lua_chon == "1":
                print(format_queue(queue))
            elif lua_chon == "2":
                xu_ly_nhan_don(queue)
            elif lua_chon == "3":
                xu_ly_pha_xong(queue)
            elif lua_chon == "4":
                xu_ly_do()
            elif lua_chon == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lỗi: Vui lòng chọn từ 1 đến 5")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        except (EOFError, KeyboardInterrupt):
            print("\nTạm biệt!")
            break
        print()


if __name__ == "__main__":
    main()
