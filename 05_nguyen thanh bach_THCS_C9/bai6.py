def la_so_nguyen_to(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
n = float(input("nhap so nguyen n:")) 
print("n la so nguyen to:",la_so_nguyen_to(n))


def in_so_nguyen_to_trong_khoang(a, b):
    print("Các số nguyên tố từ {0} tới {1}: ".format(a, b), end="")
    for i in range(a, b+1):
        if la_so_nguyen_to(i):
            print(i, end=" ")

while True:
    a = int(input("Nhập vào số nguyên thứ nhất: "))
    b = int(input("Nhập vào số nguyên thứ hai: "))
    if a <= b:
        break
    print("Nhập lại a <= b")
a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
in_so_nguyen_to_trong_khoang(a, b)