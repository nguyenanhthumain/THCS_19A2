# Nhập số tiền vnd
so_tien_vnd = float(input("Nhập số tiền bằng VNĐ: "))
# Tỷ giá
ty_gia_usd_vnd = 24500
# Chuyển đổi vnd sang usd
so_tien_usd = so_tien_vnd / ty_gia_usd_vnd
#in kết quả, làm tròn đến 2 chữ số thập phân
print(f"{so_tien_vnd} VNĐ tương đương với {so_tien_usd:.2f} USD")
