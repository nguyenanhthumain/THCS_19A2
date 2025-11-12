so_tien_gui = float(input("Nhập số tiền gửi ban đầu (VND): "))

lai_suat_nam = float(input("Nhập lãi suất hàng năm (%): "))
lai_suat_thang = lai_suat_nam / 12 / 100
lai_suat_quy = lai_suat_nam / 4 / 100
lai_suat_nam_thuc = lai_suat_nam / 100

lai_1_thang = so_tien_gui * lai_suat_thang * 1
lai_2_quy = so_tien_gui * lai_suat_quy * 2
lai_3_nam = so_tien_gui * lai_suat_nam_thuc * 3
print("Lãi sau 1 tháng:", round(lai_1_thang, 2), "VND")
print("Lãi sau 2 quý:", round(lai_2_quy, 2), "VND")
print("Lãi sau 3 năm:", round(lai_3_nam, 2), "VND")