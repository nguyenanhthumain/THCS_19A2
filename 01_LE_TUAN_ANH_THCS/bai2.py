# bài 2
tong_keo = int(input("Nhập tổng số kẹo: "))
so_hoc_sinh = int(input("Nhập số học sinh: "))
# chia kẹo để lấy phần nguyên
keo_moi_hs = tong_keo // so_hoc_sinh
# chia xong à trả số dư
keo_con_thua = tong_keo % so_hoc_sinh
print("Mỗi học sinh nhận được:", keo_moi_hs, "kẹo")
print("Số kẹo còn thừa:", keo_con_thua)