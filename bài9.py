print("Tổng đường chéo phụ")
n = int(input("Nhập kích thước ma trận (n x n): "))

ma_tran = []
print("Nhập ma trận:")
for i in range(n):
    hang = []
    for j in range(n):
        so = int(input(f"  Phần tử [{i}][{j}]: "))
        hang.append(so)
    ma_tran.append(hang)

tong = 0

for i in range(n):
    j = n - 1 - i
    tong += ma_tran[i][j]

print(f"Tổng đường chéo phụ: {tong}")