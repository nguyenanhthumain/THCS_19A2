# Nhập mức lương cơ bản và số ngày công trong tháng từ bàn phím
muc_luong_co_ban = float(input("Nhap muc luong co ban: "))
so_ngay_cong_trong_thang = int(input("Nhap so ngay cong trong thang: "))
so_ngay_cong_trong_thang_tren_22_ngay = int(input("Nhap so ngay cong trong thang tren 22 ngay: "))
so_ngay_cong_trong_thang_duoi_22_ngay = int(input("Nhap so ngay cong trong thang duoi 22 ngay: "))
# Tính tổng tiền lương nhận của nhân viên 
tong_tien_luong_nhan_cua_nhan_vien = muc_luong_co_ban/2 + 0.1 * so_ngay_cong_trong_thang_tren_22_ngay + 0.05 * so_ngay_cong_trong_thang_duoi_22_ngay
# In ra kết quả tổng tiền lương nhận của nhân viên
print(f"Tong tien luong nhan cua nhan vien: {tong_tien_luong_nhan_cua_nhan_vien} VND" )

PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai10.py
Nhap muc luong co ban: 12000000
Nhap so ngay cong trong thang: 30
Nhap so ngay cong trong thang tren 22 ngay: 24
Nhap so ngay cong trong thang duoi 22 ngay: 5
Tong tien luong nhan cua nhan vien: 6000002.65 VND
PS C:\Users\ASUS\OneDrive\demo>
