# Nhập 2 số bất kì 
so_1 = int(input("Nhập vào số thứ nhất: "))
so_2 = int(input("Nhập vào số thứ hai: "))
# Trường hợp âm
if so_1 < 0:
    so_1 = -so_1
if so_2 < 0:
    so_2 = -so_2
# Sử dùng vòng lặp while để tìm UCLN
while so_2 != 0:
    so_du = so_1 % so_2
    so_1 = so_2
    so_2 = so_du
print("UCLN của hai số là:",so_1)