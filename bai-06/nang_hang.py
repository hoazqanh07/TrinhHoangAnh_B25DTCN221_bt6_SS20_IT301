"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    hang_nhap = str(text).strip().lower()
    bang_chuan_hoa = {ten_hang.lower(): ten_hang for ten_hang in TIERS}
    if hang_nhap not in bang_chuan_hoa:
        raise ValueError("Hạng thẻ phải là một trong: " + ", ".join(TIERS))
    return bang_chuan_hoa[hang_nhap]


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    # 1. Kiểm tra định dạng mã VN và 4 chữ số
    ma_chuan = str(code).strip().upper()
    if not (len(ma_chuan) == 6 and ma_chuan.startswith("VN") and ma_chuan[2:].isdigit()):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    # 2. Kiểm tra trùng mã trong danh sách chờ
    for khach in waitlist:
        if khach[0] == ma_chuan:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {ma_chuan}")

    # 3. Kiểm tra tên không được để trống
    ten_chuan = str(name).strip()
    if not ten_chuan:
        raise ValueError("Tên hành khách không được để trống")

    # 4. Kiểm tra hạng thẻ qua hàm check_tier
    hang_chuan = check_tier(tier_text)

    # 5. Kiểm tra điểm tích lũy là số nguyên từ 0 đến 10000000
    chuoi_diem = str(points_text).strip()
    if not chuoi_diem.isdigit():
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    diem_so = int(chuoi_diem)
    if not (0 <= diem_so <= 10000000):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    # 6. Kiểm tra giờ check-in dạng HH:MM (00:00 - 23:59)
    gio_chuan = str(time_text).strip()
    if not (len(gio_chuan) == 5 and gio_chuan[2] == ":"
            and gio_chuan[:2].isdigit() and gio_chuan[3:].isdigit()):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    gio, phut = int(gio_chuan[:2]), int(gio_chuan[3:])
    if not (0 <= gio <= 23 and 0 <= phut <= 59):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((ma_chuan, ten_chuan, hang_chuan, diem_so, gio_chuan))
    return ma_chuan


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(
        waitlist,
        key=lambda khach: (TIER_RANK[khach[2]], -khach[3], khach[4], khach[0]),
    )


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    so_nguoi_cho = len(waitlist)
    if so_nguoi_cho == 0:
        raise ValueError("Danh sách chờ đang trống")

    chuoi_ghe = str(seats_text).strip()
    if not chuoi_ghe.isdigit() or not (1 <= int(chuoi_ghe) <= so_nguoi_cho):
        raise ValueError(f"Số ghế phải từ 1 đến {so_nguoi_cho}")
    so_ghe = int(chuoi_ghe)

    ds_uu_tien = priority_list(waitlist)
    ds_duoc_cap = ds_uu_tien[:so_ghe]
    ma_duoc_cap = {khach[0] for khach in ds_duoc_cap}

    # Xóa người được cấp và giữ nguyên thứ tự đăng ký của người còn lại
    waitlist[:] = [khach for khach in waitlist if khach[0] not in ma_duoc_cap]
    return ds_duoc_cap
