# Nhập số tiền bằng VND 
tien_bang_vnd = float(input("Nhap so tien bang vnd :"))
# Tỷ giá
ty_gia = 24500
# Chuyển sang tiền bằng USD
tien_bang_usd = tien_bang_vnd / ty_gia
# in ra kết quả số tiền bằng USD
print(f"Tien USD : {tien_bang_usd :.2f} USD")

PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai4.py
Nhap so tien bang vnd :45000.00
Tien USD : 1.84 USD
PS C:\Users\ASUS\OneDrive\demo>
