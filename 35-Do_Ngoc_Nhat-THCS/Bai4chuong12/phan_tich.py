from du_lieu import danh_sach,tu_dien
list = [3,6,1,8,5]
diction = {"ten": "Nhật", "tuoi": 18, "thanh_pho": "Hanoi"}
a = danh_sach.sap_xep_tang_dan(list)
b = tu_dien.lay_gia_tri(diction,"ten")
print(a)
print(b)