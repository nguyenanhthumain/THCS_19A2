# bài 10
luong_cb = float(input("nhập luong cơ bản:"))
ngay_cong = int(input("nhập ngày công:"))
luong = (luong_cb / 22) * ngay_cong
if ngay_cong > 22:
    luong *= 1.1
elif ngay_cong < 22:
    luong *= 0,95
print("lương thực nhận:", round(luong, 2), "VND")