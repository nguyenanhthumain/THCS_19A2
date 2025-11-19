a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))

while b != 0:
    test = b
    b = a % b
    a = test

print("UCLN là:", a)