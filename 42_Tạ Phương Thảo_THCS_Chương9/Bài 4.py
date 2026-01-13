def tinh_trung_binh_cong(a,b,c):
    x=(a+b+c)/3
    return x
a=float(input("nhập số a:"))
b=float(input("nhập số b: "))
c=float(input("nhập số c: "))
ket_qua=tinh_trung_binh_cong(a,b,c)
print(f"trung bình cộng của ba số là: {ket_qua :.2f}")