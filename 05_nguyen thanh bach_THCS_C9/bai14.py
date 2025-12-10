a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))
tinh_tong = lambda a, b: a + b
print("Tổng của hai số vừa nhập: " + str(round(tinh_tong(a, b),2)))
