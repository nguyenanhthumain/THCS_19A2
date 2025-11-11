# Nhập mức lương và số ngày công
luong_co_ban = float(input("Nhập mức lương cơ bản: "))
so_ngay_cong = int(input("Nhập số ngày công: "))
# Định nghĩa hẳng số
Ngay_chuan = 22
Ty_le_thuong = 0.10  
Ty_le_phat = 0.05
# Tính lương cơ bản một ngày và tổng lương tạm tính
luong_mot_ngay = luong_co_ban / Ngay_chuan
tong_luong_tam_tinh = luong_mot_ngay * so_ngay_cong
# Tính tiền Thưởng và tiền Phạt
tien_thuong = tong_luong_tam_tinh * Ty_le_thuong * (so_ngay_cong > Ngay_chuan)
tien_phat = tong_luong_tam_tinh * Ty_le_phat * (so_ngay_cong < Ngay_chuan)
# Tính lương cuối cùng
luong_cuoi_cung = tong_luong_tam_tinh + tien_thuong - tien_phat
# In kết quả
print(f"Lương cuối cùng nhận được:{luong_cuoi_cung:,.0f} VNĐ")