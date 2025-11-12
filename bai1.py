# Nhập giá sản phẩm và số lượng mua từ bàn phím
gia_san_pham=float(input("Nhap gia san pham :"))
so_luong=int(input("Nhap so luong mua :"))
# Tổng chi phí và thuế VAT 10%
tong_chi_phi= gia_san_pham + so_luong
thue_vat = tong_chi_phi * 0.10
tong_tien_phai_tra = tong_chi_phi + thue_vat
# In tổng tiền phải trả, làm tròn đến 2 chữ số thập phân
print(f"tong_tien_phai_tra :{tong_tien_phai_tra:.2f} VND ")

SyntaxError: invalid decimal literal
PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/main.py
Nhap gia san pham :45000
Nhap so luong mua :5
tong_tien_phai_tra :49505.50 VND
PS C:\Users\ASUS\OneDrive\demo>
