# Nhập số tiền gửi và lãi suất
tien_gui = float(input("Nhập số tiền gửi ban đầu: "))
lai_suat_nam = float(input("Nhập lãi suất hàng năm (%): "))

# Đổi lãi suất % sang dạng số thập phân
lai_suat = lai_suat_nam / 100

# Tính lãi đơn
lai_1_thang = tien_gui * lai_suat * (1/12)
lai_2_quy = tien_gui * lai_suat * (1/2)
lai_3_nam = tien_gui * lai_suat * 3

# In kết quả
print("Lãi sau 1 tháng:", round(lai_1_thang, 2))
print("Lãi sau 2 quý:", round(lai_2_quy, 2))
print("Lãi sau 3 năm:", round(lai_3_nam, 2))
