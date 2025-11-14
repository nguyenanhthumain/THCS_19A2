soluong = int(input("So luong mua: "))
gia = int(input("Gia san pham: "))
vat = (soluong + gia) * 0.1
tienphaitra = vat + (soluong * gia)
print(tienphaitra)