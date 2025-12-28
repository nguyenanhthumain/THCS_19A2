import os

# Tên package
package_name = "du_lieu"

# 1. Tạo thư mục package nếu chưa tồn tại
if not os.path.exists(package_name):
    os.makedirs(package_name)

# 2. Tạo file __init__.py để xác nhận đây là một package
with open(os.path.join(package_name, "__init__.py"), "w", encoding="utf-8") as f:
    pass

# 3. Tạo module danh_sach.py
danh_sach_content = """def sap_xep_tang_dan(danh_sach):
    return sorted(danh_sach)
"""
with open(os.path.join(package_name, "danh_sach.py"), "w", encoding="utf-8") as f:
    f.write(danh_sach_content)

# 4. Tạo module tu_dien.py
tu_dien_content = """def lay_gia_tri(tu_dien, khoa):
    return tu_dien.get(khoa, "Không tìm thấy khóa này")
"""
with open(os.path.join(package_name, "tu_dien.py"), "w", encoding="utf-8") as f:
    f.write(tu_dien_content)

# 5. Tạo file phan_tich.py nằm bên ngoài package
phan_tich_content = """from du_lieu.danh_sach import sap_xep_tang_dan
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
"""
with open("phan_tich.py", "w", encoding="utf-8") as f:
    f.write(phan_tich_content)

print("Đã tạo xong package 'du_lieu' và file 'phan_tich.py'!")