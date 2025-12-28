from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

ds = [8, 3, 5, 1]
td = {"ten": "Thanh Thảo", "lop": "DHKL19A2", "truong": "Kinh Kĩ"}

print("Danh sách sau sắp xếp:", sap_xep_tang_dan(ds))
print("Giá trị theo khóa 'lop':", lay_gia_tri(td, "lop"))
