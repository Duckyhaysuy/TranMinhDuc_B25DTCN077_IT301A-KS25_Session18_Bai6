

import subprocess
import sys
from pathlib import Path

import hang_cho_pha as h

THU_MUC = Path(__file__).resolve().parent


def ma_theo_thu_tu(orders):
    return [don["ma"] for don in orders]


def bao_loi(ham, *tham_so):
    try:
        ham(*tham_so)
    except ValueError as loi:
        return str(loi)
    return None


def muc_1_sap_xep():
    queue = h.make_orders()
    goc = list(queue)
    dung = ["CH101", "CH104", "CH102", "CH103", "CH105"]
    assert ma_theo_thu_tu(h.insertion_sort(queue)) == dung, "Insertion sai thứ tự"
    assert ma_theo_thu_tu(h.selection_sort(queue)) == dung, "Selection sai thứ tự"
    h.format_queue(queue)
    assert queue == goc, "Hàng chờ bị sửa khi xếp hoặc xem"
    assert h.format_queue([]) == "Không có đơn chờ"


def muc_2_nhan_don():
    queue = h.make_orders()
    assert h.nhan_don(queue, "ch106", "07:00", "Matcha")["ma"] == "CH106"
    assert h.nhan_don(queue, "CH107", "22:00", "Latte")["gio"] == "22:00"

    goc = list(queue)
    loi_ma = "Mã đơn phải có dạng CH và 3 chữ số"
    loi_gio = "Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00"
    for ma in ("", "AB123", "CH12", "CH1234"):
        assert bao_loi(h.nhan_don, queue, ma, "08:00", "x") == loi_ma, ma
    for gio in ("", "6:30", "06:59", "22:01", "08:60", "abc"):
        assert bao_loi(h.nhan_don, queue, "CH200", gio, "x") == loi_gio, gio
    assert bao_loi(h.nhan_don, queue, "ch101", "08:00", "x") == "Mã đơn đã có: CH101"
    assert bao_loi(h.nhan_don, queue, "CH200", "08:00", "  ") == "Tên món không được để trống"
    assert queue == goc, "Dữ liệu sai vẫn làm thay đổi hàng chờ"


def muc_3_pha_xong():
    queue = h.make_orders()
    thu_tu = [h.pha_xong(queue)["ma"] for _ in range(5)]
    assert thu_tu == ["CH101", "CH104", "CH102", "CH103", "CH105"]
    assert queue == []
    assert bao_loi(h.pha_xong, queue) == "Không có đơn chờ"


def muc_4_do_thoi_gian():
    ket_qua = [h.do_hai_cach(n) for n in (1000, 2000, 4000)]
    for ms_insertion, ms_selection, so_byte in ket_qua:
        assert ms_insertion * 5 < ms_selection, "Insertion chưa nhanh hơn nhiều lần"
        assert so_byte > 0
    for truoc, sau in zip(ket_qua, ket_qua[1:]):
        assert 2.5 < sau[1] / truoc[1] < 6, "Selection không tăng gần 4 lần"


def muc_5_chay_main():
    cac_phim = [
        "1",
        "2", "ch106", "08:03", "Matcha",
        "2", "CH101", "08:10", "Trà sữa",
        "2", "CH107", "6:30", "Espresso",
        "2", "AB1", "08:00", "x",
        "2", "CH108", "09:00", "",
        "abc",
        "3", "3", "3", "3", "3", "3", "3",
        "1",
        "5",
    ]
    ket_qua = subprocess.run(
        [sys.executable, "-X", "utf8", str(THU_MUC / "main.py")],
        input="\n".join(cac_phim) + "\n",
        capture_output=True,
        encoding="utf-8",
        timeout=60,
        cwd=THU_MUC,
    )
    assert ket_qua.returncode == 0, ket_qua.stderr
    for thong_bao in (
        "1. 08:05 | CH101 | Cà phê sữa đá",
        "Đã nhận CH106",
        "Lỗi: Mã đơn đã có: CH101",
        "Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00",
        "Lỗi: Mã đơn phải có dạng CH và 3 chữ số",
        "Lỗi: Tên món không được để trống",
        "Mời nhận CH106: Matcha (đặt lúc 08:03)",
        "Lỗi: Không có đơn chờ",
    ):
        assert thong_bao in ket_qua.stdout, f"Thiếu: {thong_bao}"


if __name__ == "__main__":
    # Tránh lỗi hiển thị tiếng Việt trên Windows
    sys.stdout.reconfigure(encoding="utf-8")
    cac_muc = [muc_1_sap_xep, muc_2_nhan_don, muc_3_pha_xong,
               muc_4_do_thoi_gian, muc_5_chay_main]
    so_dat = 0
    for muc in cac_muc:
        try:
            muc()
            so_dat += 1
            print(f"ĐẠT   {muc.__name__}")
        except Exception as loi:
            print(f"HỎNG  {muc.__name__}: {loi}")
    print(f"Kết quả: {so_dat}/{len(cac_muc)} mục")
    sys.exit(0 if so_dat == len(cac_muc) else 1)
