# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Không có (đọc `waitlist`) | `<stt>. <mã> <tên> \| <hạng> \| <điểm> điểm \| <giờ>` | Rỗng: `Danh sách chờ đang trống`. Không sửa danh sách gốc; cùng hạng/điểm thì check-in sớm trước, cùng giờ thì mã nhỏ trước |
| 2. Thêm hành khách chờ | `code`, `name`, `tier`, `points`, `check_in` (`str`) | `Đã thêm <MÃ>` | Thứ tự lỗi: `Mã hành khách phải có dạng VN và 4 chữ số` → `Hành khách đã trong danh sách chờ: <mã>` → `Tên hành khách không được để trống` → `Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường` → `Điểm tích lũy phải là số nguyên từ 0 đến 10000000` → `Giờ check-in phải có dạng HH:MM` |
| 3. Cấp ghế Thương gia | `seats_text` (`str` số nguyên `1..n`) | Danh sách `k` người được cấp ghế và `Còn <n> hành khách chờ` | Rỗng: `Lỗi: Danh sách chờ đang trống`; sai số ghế: `Lỗi: Số ghế phải từ 1 đến <n>`; người còn lại giữ nguyên thứ tự đăng ký |
| 4. Thoát | `"4"` (`str`) | `Đã thoát chương trình.` rồi dừng | Chọn sai: `Lỗi: Vui lòng chọn chức năng từ 1 đến 4` |

## 2. Luồng chương trình

Khởi tạo `ds_cho = make_waitlist()`, lặp vô hạn:
1. In menu (`show_menu()`) và đọc `lua_chon` (`1-4`).
2. `1`: nếu `ds_cho` rỗng báo `Danh sách chờ đang trống`, ngược lại gọi `priority_list(ds_cho)` và in từng dòng.
3. `2`: nhập mã, tên, hạng, điểm, giờ → gọi `add_passenger(...)` → thành công in `Đã thêm <MÃ>`, lỗi in `Lỗi: <thông báo>`.
4. `3`: nếu `ds_cho` rỗng báo `Lỗi: Danh sách chờ đang trống`; ngược lại nhập số ghế → gọi `upgrade(ds_cho, so_ghe)` → in người được nâng hạng và `Còn <n> hành khách chờ`.
5. `4`: thoát vòng lặp; nhập khác `1`–`4`: báo lỗi và lặp lại.

## 3. Khóa tuple, chạy tay

**Khóa tuple:** `(TIER_RANK[hang], -diem, gio, ma)`. Python so sánh lần lượt từng phần tử từ trái sang phải:
1. `TIER_RANK[hang]` tăng dần (`0`: Bạch kim → `4`: Thường).
2. `-diem` tăng dần (tức điểm giảm dần, không cần `reverse=True`).
3. `gio` tăng dần (check-in sớm trước).
4. `ma` tăng dần (mã nhỏ trước).

**Chạy tay trên 7 hành khách mẫu:**
- `VN1003 Chi` (Bạch kim, 150000, 07:20) → `(0, -150000, "07:20", "VN1003")`
- `VN1007 Khánh` (Vàng, 120000, 07:05) → `(1, -120000, "07:05", "VN1007")`
- `VN1004 Dũng` (Vàng, 88000, 06:30) → `(1, -88000, "06:30", "VN1004")`
- `VN1002 Bình` (Vàng, 88000, 06:55) → `(1, -88000, "06:55", "VN1002")`
- `VN1005 Giang` (Titan, 61000, 06:10) → `(2, -61000, "06:10", "VN1005")`
- `VN1001 An` (Bạc, 52000, 06:40) → `(3, -52000, "06:40", "VN1001")`
- `VN1006 Hà` (Thường, 0, 06:05) → `(4, 0, "06:05", "VN1006")`

**Thứ tự kết quả:** `1. VN1003 Chi` → `2. VN1007 Khánh` → `3. VN1004 Dũng` → `4. VN1002 Bình` → `5. VN1005 Giang` → `6. VN1001 An` → `7. VN1006 Hà`.

## 4. Hai cách làm sai và kết quả sai

- **So tên hạng thẻ như chuỗi:** Python so theo bảng mã chữ cái nên `"Bạc" < "Bạch kim" < "Thường" < "Titan" < "Vàng"`. Kết quả `VN1001 An` (Bạc) đứng trước `VN1003 Chi` (Bạch kim), và `VN1006 Hà` (Thường) đứng trước cả Titan lẫn Vàng.
- **Dùng khóa `(hạng, điểm, giờ)` kèm `reverse=True`:** Bị đảo ngược cả tiêu chí giờ check-in. Với `VN1004 Dũng` (Vàng, 88000, `06:30`) và `VN1002 Bình` (Vàng, 88000, `06:55`), `VN1002` (`06:55`) bị xếp trước `VN1004` (`06:30`).

## 5. Big-O

- **`priority_list`:** Dùng `sorted` (Timsort) trên `n` hành khách → O(n \log n) thời gian, O(n) bộ nhớ phụ.
- **`upgrade`:** Gọi `priority_list` ($O(n \log n)$), tạo `set` mã được nâng hạng ($O(k)$) và lọc giữ thứ tự người còn lại ($O(n)$) → tổng O(n \log n).
- **Vì sao tra `TIER_RANK` là O(1):** `TIER_RANK` là `dict` (bảng băm — hash table), Python băm khóa để truy cập trực tiếp ô nhớ thay vì duyệt tuần tự.
