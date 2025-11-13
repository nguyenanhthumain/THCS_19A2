# bài 1
# nhập giá ( là số thực ) và nhập số lượng ( là số nguyên )
gia = input("nhập giá sản phẩm")
gia = float(gia)
so_luong = input("nhập số lượng")
so_luong = int(so_luong)
# tính tổng chi phí và thuế VAT 10%
tong_chi_phi = gia * so_luong
thue_VAT = tong_chi_phi * 0.1
tong_tien = tong_chi_phi + thue_VAT
print("tong tiền phải trả là:", round(tong_tien, 2))