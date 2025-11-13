gia = float(input("Nhập giá sản phẩm: "))
so_luong = int(input("Nhập số lượng: "))
tong_chi_phi = gia * so_luong
thue_vat = tong_chi_phi * 0.10
tong_phai_tra = tong_chi_phi + thue_vat
print("Tổng số tiền phải trả:", round(tong_phai_tra, 2))