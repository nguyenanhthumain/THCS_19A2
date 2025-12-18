matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(matrix)
tong = 0
for i in range(n):
    tong += matrix[i][n - 1 - i]
print("Tổng đường chéo phụ:", tong)