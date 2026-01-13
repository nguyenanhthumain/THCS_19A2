
def la_so_nguyen_to(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
n=int(input("nhập số n: "))
ket_qua=la_so_nguyen_to(n)
print(f"kết quả là: {ket_qua}")

def in_so_nguyen_to_trong_khoang(a, b):
    """Nhận vào hai số nguyên a và b, in ra tất cả các số nguyên tố trong khoảng từ a đến b."""
    if a > b:
        a, b = b, a
    print(f"Các số nguyên tố trong khoảng từ {a} đến {b} là:")
    so_nguyen_to_tim_duoc = []
    for n in range(a, b + 1):
        if la_so_nguyen_to(n):
            so_nguyen_to_tim_duoc.append(n)
            
    if so_nguyen_to_tim_duoc:
        print(*so_nguyen_to_tim_duoc, sep=", ")
    else:
        print("Không tìm thấy số nguyên tố nào trong khoảng này.")
a=int(input("nhập số a:"))
b=int(input("nhập số b:"))
kết_quả=in_so_nguyen_to_trong_khoang(a,b)
print(kết_quả)



