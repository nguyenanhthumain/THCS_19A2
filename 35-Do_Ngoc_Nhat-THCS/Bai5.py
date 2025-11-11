# Nhập số tiền gửi ban đầu và lãi suất hàng năm
so_tien_goc = float(input("Nhập số tiền gửi ban đầu: "))
lai_suat_nam = float(input("Nhập lãi suất hàng năm (%): "))
# Chuyển đổi lãi suất
lai_suat_thang = lai_suat_nam / 12
lai_suat_quy = lai_suat_nam / 4
# Tính lãi đơn
lai_1_thang = so_tien_goc * (lai_suat_thang / 100)
lai_2_quy = so_tien_goc * (lai_suat_quy / 100) * 2
lai_3_nam = so_tien_goc * (lai_suat_nam / 100) * 3
# In kết quả
print(f"Tiền lãi sau 1 tháng: {lai_1_thang:.2f}")
print(f"Tiền lãi sau 2 quý: {lai_2_quy:.2f}")
print(f"Tiền lãi sau 3 năm: {lai_3_nam:.2f}")