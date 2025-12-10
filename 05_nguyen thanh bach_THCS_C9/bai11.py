tinh_tich = lambda a, b, c: a * b * c

a = float(input("Nhập số thứ nhất (a): "))
b = float(input("Nhập số thứ hai (b): "))
c = float(input("Nhập số thứ ba (c): "))

ket_qua = tinh_tich(a, b, c)
print(f"Tích của ba số là: {ket_qua}")