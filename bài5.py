
a = float(input("Số tiền gửi ban đầu (VNĐ): "))
b = float(input("Lãi suất năm (%/năm): ")) / 100 
so_tien_lai_sau_1_thang = a * b * (1/12)
so_tien_lai_sau_2_quy = a * b * (6/12)
so_tien_lai_sau_3_nam = a * b * 3
print("Số tiền lãi sau 1 tháng là:", round(so_tien_lai_sau_1_thang, 2), "VNĐ")
print("Số tiền lãi sau 2 quý là:", round(so_tien_lai_sau_2_quy, 2), "VNĐ")
print("Số tiền lãi sau 3 năm là:", round(so_tien_lai_sau_3_nam, 2), "VNĐ")


