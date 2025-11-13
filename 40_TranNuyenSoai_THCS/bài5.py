tien_gui = float(input("Nhập số tiền gửi ban đầu: "))
lai_suat = float(input("Nhập lãi suất hằng năm (%): ")) / 100
so_nam = int(input("Nhập số năm gửi: "))
tien_lai = tien_gui * lai_suat * so_nam
print("Tổng tiền lãi sau", so_nam, "năm là:", round(tien_lai, 2))