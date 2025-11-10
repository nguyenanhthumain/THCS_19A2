# Nhập số tiền VNĐ
vnd = float(input("Nhập số tiền (VNĐ): "))

# Tỷ giá
ty_gia = 24500  # 1 USD = 24.500 VNĐ

# Chuyển đổi sang USD
usd = vnd / ty_gia

# In kết quả, làm tròn 2 chữ số thập phân
print("Số tiền quy đổi sang USD là:", round(usd, 2))
