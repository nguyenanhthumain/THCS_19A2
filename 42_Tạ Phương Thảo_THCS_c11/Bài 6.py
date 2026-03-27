n = int(input("Bạn muốn nhập bao nhiêu số: "))
tong_chan = 0
tong_le = 0
for i in range(n):
    num = int(input(f"Nhập số thứ {i + 1}: "))
    if num % 2 == 0:
        tong_chan = tong_chan + num
    else:
        tong_le = tong_le + num
print("Tổng các số chẵn là:", tong_chan)
print("Tổng các số lẻ là:", tong_le)