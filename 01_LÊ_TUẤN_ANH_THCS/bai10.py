m = int(input("Nhập số hàng: "))
n = int(input("Nhập số cột: "))

a = []
for i in range(m):
    row = []
    for j in range(n):
        row.append(int(input()))
    a.append(row)

max_tong = None
hang_max = 0

for i in range(m):
    tong = 0
    for j in range(n):
        tong += a[i][j]
    if max_tong is None or tong > max_tong:
        max_tong = tong
        hang_max = i

print("Hàng có tổng lớn nhất là hàng:", hang_max)