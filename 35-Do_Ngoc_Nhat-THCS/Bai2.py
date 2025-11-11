# Nhập tổng số kẹo từ bàn phím
so_keo_tong = int(input("Nhập tổng số kẹo: "))
# Nhập số học sinh từ bàn phím
so_hoc_sinh = int(input("Nhập số học sinh: "))
# Tính số kẹo mỗi học sinh nhận được
keo_moi_hoc_sinh = so_keo_tong // so_hoc_sinh
# Tính số kẹo còn thừa
keo_con_thua = so_keo_tong % so_hoc_sinh
# In kết quả
print(f"Mỗi học sinh nhận được: {keo_moi_hoc_sinh} viên kẹo")
print(f"Số kẹo còn thừa là: {keo_con_thua} viên kẹo")