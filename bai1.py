n = int(input("Nhap so: "))

i = 0
test = False
while i * i <= n:
    if i * i == n:
        test = True
        break
    i += 1

if test:
    print("So ban nhap la so chinh phuong")
else :
    print("So ban nhap khong phai so chinh phuong")