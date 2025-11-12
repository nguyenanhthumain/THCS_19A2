luong_co_ban = float(input("Lương:"))
Ngay_cong = float(input("số ngày công:"))
luong_duoc_nhan = (luong_co_ban/22) * Ngay_cong *(1+0.10 *(Ngay_cong>22)-0.05*(Ngay_cong<22))
print("lương nhận được là:", round(luong_duoc_nhan,2))
