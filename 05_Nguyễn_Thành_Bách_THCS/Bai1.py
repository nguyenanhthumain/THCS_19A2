gia_san_pham = float(input("Nhập giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))
tong_chi_phi = gia_san_pham * so_luong
thue_VAT = tong_chi_phi * 0.1
tong_tien_phai_tra = tong_chi_phi + thue_VAT
print("Tổng tiền phải trả:", round(tong_tien_phai_tra, 2))