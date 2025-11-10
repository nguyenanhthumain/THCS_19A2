# Nhập lương cơ bản và số ngày công
luong_cb = float(input("Nhập mức lương cơ bản: "))
ngay_cong = int(input("Nhập số ngày công trong tháng: "))

# Lương một ngày
luong_1_ngay = luong_cb / 22

# Lương theo ngày công
luong_chinh = luong_1_ngay * ngay_cong

# Tính thưởng/phạt
if ngay_cong > 22:
    thuong = luong_chinh * 0.10
    phat = 0
elif ngay_cong < 22:
    thuong = 0
    phat = luong_chinh * 0.05
else:
    thuong = 0
    phat = 0

# Tổng lương thực nhận
tong_luong = luong_chinh + thuong - phat

# In kết quả
print("Tổng lương thực nhận là:", round(tong_luong, 2))
