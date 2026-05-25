from datetime import datetime

# ==============================
# HỆ THỐNG TIẾP NHẬN BỆNH NHÂN
# ==============================

print("=" * 50)
print("      HỆ THỐNG TIẾP NHẬN BỆNH NHÂN")
print("=" * 50)

# Nhập thông tin bệnh nhân
ho_ten = input("Nhập họ tên bệnh nhân: ")
ma_benh_an = input("Nhập mã bệnh án: ")
khoa_kham = input("Nhập khoa/phòng khám: ")

# Tạo số thứ tự khám
so_thu_tu = "01"

# Lấy thời gian hiện tại
thoi_gian = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

# Hiển thị phiếu khám bệnh điện tử
print("\n")
print("=" * 50)
print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("=" * 50)

print(f"Họ tên bệnh nhân : {ho_ten}")
print(f"Mã bệnh án       : {ma_benh_an}")
print(f"Khoa khám        : {khoa_kham}")
print(f"Số thứ tự khám   : {so_thu_tu}")
print(f"Thời gian nhận   : {thoi_gian}")

print("=" * 50)
print(" Tiếp nhận bệnh nhân thành công!")
print("=" * 50)