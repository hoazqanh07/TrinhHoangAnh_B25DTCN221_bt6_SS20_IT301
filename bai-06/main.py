"""Chương trình menu dòng lệnh danh sách chờ nâng hạng Vietnam Airlines. Chạy: python main.py"""
from nang_hang import make_waitlist, add_passenger, priority_list, upgrade


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. VN1003 Chi | Bạch kim | 150000 điểm | 07:20"."""
    for k, (code, name, tier, points, time) in enumerate(rows, 1):
        print("%d. %s %s | %s | %d điểm | %s" % (k, code, name, tier, points, time))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ds_cho = make_waitlist()

    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            if not ds_cho:
                print("Danh sách chờ đang trống")
            else:
                show_rows(priority_list(ds_cho))

        elif lua_chon == "2":
            ma_nhap = input("Mã hành khách: ")
            ten_nhap = input("Tên: ")
            hang_nhap = input("Hạng thẻ: ")
            diem_nhap = input("Điểm tích lũy: ")
            gio_nhap = input("Giờ check-in (HH:MM): ")
            try:
                ma_chuan = add_passenger(ds_cho, ma_nhap, ten_nhap, hang_nhap, diem_nhap, gio_nhap)
                print("Đã thêm %s" % ma_chuan)
            except ValueError as loi:
                print("Lỗi: %s" % loi)

        elif lua_chon == "3":
            if not ds_cho:
                print("Lỗi: Danh sách chờ đang trống")
                continue
            so_ghe_nhap = input("Số ghế trống: ")
            try:
                ds_duoc_cap = upgrade(ds_cho, so_ghe_nhap)
                show_rows(ds_duoc_cap)
                print("Còn %d hành khách chờ" % len(ds_cho))
            except ValueError as loi:
                print("Lỗi: %s" % loi)

        elif lua_chon == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4")


if __name__ == "__main__":
    main()
