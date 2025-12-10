the_tich = lambda a: a ** 3
a = float(input("Nhập cạnh a của hình lập phương: "))
if a < 0:
    print("Cạnh a phải không âm!")
else:
    print("Thể tích hình lập phương là:", the_tich(a))