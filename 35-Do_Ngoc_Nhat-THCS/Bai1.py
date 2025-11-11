gia_san_pham = float(input("Nhập giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))
# Tính tổng chi phí ban đầu
tong_chi_phi_truoc_thue = gia_san_pham * so_luong
# Tính thuế VAT (10%)
thue_vat = tong_chi_phi_truoc_thue * 0.10
# Tính tổng tiền phải trả (bao gồm thuế)
tong_tien_tra = tong_chi_phi_truoc_thue + thue_vat
# In kết quả, làm tròn đến 2 chữ số thập phân
print(f"Tổng tiền phải trả là: {tong_tien_tra:.2f}")