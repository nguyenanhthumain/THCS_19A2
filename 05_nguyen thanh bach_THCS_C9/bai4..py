def tinh_trung_binh_cong(a, b, c):
    trung_binh = (a + b + c) / 3
    return trung_binh
a = float(input("Nhập số thứ nhất (a): "))
b = float(input("Nhập số thứ hai (b): "))
c = float(input("Nhập số thứ ba (c): "))
ket_qua_tbc = tinh_trung_binh_cong(a, b, c)
print(f"Kết quả: Trung bình cộng của ba số là: {ket_qua_tbc}")