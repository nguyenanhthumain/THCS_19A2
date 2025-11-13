luong_co_ban = float(input("Nhập mức lương cơ bản: "))
so_ngay_lam = int(input("Nhập số ngày làm việc trong tháng: "))

luong_mot_ngay = luong_co_ban / 22
tien_thuong = 0
tien_phat = 0

if so_ngay_lam > 22:
    tien_thuong = (so_ngay_lam - 22) * luong_mot_ngay * 0.1
elif so_ngay_lam < 22:
    tien_phat = (22 - so_ngay_lam) * luong_mot_ngay * 0.05

tong_luong = luong_co_ban + tien_thuong - tien_phat
print("Tổng lương thực nhận là:", round(tong_luong, 2))