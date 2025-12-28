from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

danh_sach_so = [34, 12, 89, 5, 23, 67]
danh_sach_da_sap_xep = sap_xep_tang_dan(danh_sach_so)
print(f"Danh sách gốc: {danh_sach_so}")
print(f"Danh sách đã sắp xếp: {danh_sach_da_sap_xep}")

sinh_vien = {
    "ten": "Nguyen Van A",
    "tuoi": 20,
    "mssv": "SV001",
    "khoa": "CNTT"
}

print("\nTừ điển sinh viên:")
for key, value in sinh_vien.items():
    print(f"  {key}: {value}")

print(f"\nLấy giá trị với khóa 'tuoi': {lay_gia_tri(sinh_vien, 'tuoi')}")
print(f"Lấy giá trị với khóa 'diem': {lay_gia_tri(sinh_vien, 'diem')}")