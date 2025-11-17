a = int(input("nhập a:"))
b = int(input("nhập b:"))
# lặp lại cho đến khi phần dư bằng 0
while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a 
print("UCLN là:", a)
