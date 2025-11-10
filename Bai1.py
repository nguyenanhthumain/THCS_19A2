# Nhập giá sản phẩm và số lượng
gia = float(input("Nhập giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))

# Tính tổng chi phí
tong_chi_phi = gia * so_luong

# Thuế VAT 10%
vat = tong_chi_phi * 0.10

# Tổng tiền phải trả
tong_tien = tong_chi_phi + vat

# In kết quả, làm tròn 2 chữ số thập phân
print("Tổng tiền phải trả:", round(tong_tien, 2))
