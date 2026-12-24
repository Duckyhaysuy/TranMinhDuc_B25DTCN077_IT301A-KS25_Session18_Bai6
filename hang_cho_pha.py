"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import re
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    """Giờ HH:MM từ 07:00 đến 22:00; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    if re.fullmatch(r"[0-9]{2}:[0-9]{2}", time_text) is None:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")

    hour, minute = (int(part) for part in time_text.split(":"))
    if minute > 59 or not (7 <= hour <= 22) or (hour == 22 and minute > 0):
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    return time_text


def add_order(orders, code, time_text, drink):
    """Nhận đơn mới vào cuối; mã CH + 3 chữ số, không trùng; trả mã."""
    normalized_code = code.strip().upper()
    if re.fullmatch(r"CH[0-9]{3}", normalized_code) is None:
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    if any(order[0].upper() == normalized_code for order in orders):
        raise ValueError(f"Mã đơn đã có: {normalized_code}")

    normalized_time = check_time(time_text)
    normalized_drink = drink.strip()
    if not normalized_drink:
        raise ValueError("Tên món không được để trống")

    orders.append((normalized_code, normalized_time, normalized_drink))
    return normalized_code


def insertion_view(orders):
    """List MỚI theo giờ đặt tăng dần, cùng giờ theo mã; Insertion sort; không sửa orders."""
    ordered = list(orders)
    for index in range(1, len(ordered)):
        current = ordered[index]
        position = index - 1
        while position >= 0 and (
            ordered[position][1] > current[1]
            or (
                ordered[position][1] == current[1]
                and ordered[position][0].upper() > current[0].upper()
            )
        ):
            ordered[position + 1] = ordered[position]
            position -= 1
        ordered[position + 1] = current
    return ordered


def selection_view(orders):
    """Cùng kết quả với insertion_view nhưng bằng Selection sort (để đo so sánh)."""
    ordered = list(orders)
    for start in range(len(ordered) - 1):
        smallest = start
        for index in range(start + 1, len(ordered)):
            candidate = ordered[index]
            current_smallest = ordered[smallest]
            if (
                candidate[1] < current_smallest[1]
                or (
                    candidate[1] == current_smallest[1]
                    and candidate[0].upper() < current_smallest[0].upper()
                )
            ):
                smallest = index
        if smallest != start:
            ordered[start], ordered[smallest] = ordered[smallest], ordered[start]
    return ordered


def serve(orders):
    """Lấy ra đơn sớm nhất (theo insertion_view) khỏi hàng chờ; trả đơn đó."""
    if not orders:
        raise ValueError("Không có đơn chờ")

    first_order = insertion_view(orders)[0]
    orders.remove(first_order)
    return first_order


def bench(size):
    """(size, ms Insertion, ms Selection, số byte của list chép) trên hàng chờ gần xếp xong: đã xếp rồi chen 5 đơn muộn ở đầu."""
    # Tạo phần đã xếp với giờ tăng dần, rồi đặt 5 đơn muộn lên đầu danh sách.
    ordered = []
    for index in range(size - 5):
        minute_of_day = 7 * 60 + index * (15 * 60) // max(size - 5, 1)
        hour, minute = divmod(minute_of_day, 60)
        ordered.append(
            (f"CH{index:06d}", f"{hour:02d}:{minute:02d}", f"Món {index}")
        )

    late_orders = [
        (f"CH{size + index:06d}", "22:00", f"Món muộn {index}")
        for index in range(5)
    ]
    near_sorted = late_orders + ordered

    insertion_seconds = min(
        timeit.repeat(lambda: insertion_view(near_sorted), repeat=3, number=1)
    )
    selection_seconds = min(
        timeit.repeat(lambda: selection_view(near_sorted), repeat=3, number=1)
    )
    copied_list_bytes = sys.getsizeof(list(near_sorted))
    return (
        size,
        insertion_seconds * 1000,
        selection_seconds * 1000,
        copied_list_bytes,
    )