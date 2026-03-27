m = int(input("Nhập số dòng của ma trận: "))
n = int(input("Nhập số cột của ma trận: "))
a = []
for i in range(m):
    row = []
    for j in range(n):
        x = int(input(f"Nhập phần tử a[{i}][{j}]: "))
        row.append(x)
    a.append(row)
max_sum = None
row_index = 0
for i in range(m):
    s = 0
    for j in range(n):
        s += a[i][j]
    if max_sum is None or s > max_sum:
        max_sum = s
        row_index = i
print("Hàng có tổng lớn nhất là hàng:", row_index)
print("Tổng lớn nhất:", max_sum)
