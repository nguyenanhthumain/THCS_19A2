from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

# Kiểm tra hàm sắp xếp danh sách
ds_so = [15, 2, 8, 20, 1]
ds_da_sap_xep = sap_xep_tang_dan(ds_so)
print(f"Danh sách ban đầu: {ds_so}")
print(f"Danh sách sau khi sắp xếp: {ds_da_sap_xep}")

# Kiểm tra hàm lấy giá trị từ điển
thong_tin = {"ten": "Python", "phien_ban": 3.12, "loai": "Ngon ngu lap trinh"}
khoa_can_tim = "ten"
gia_tri = lay_gia_tri(thong_tin, khoa_can_tim)
print(f"Giá trị của khóa '{khoa_can_tim}' là: {gia_tri}")
