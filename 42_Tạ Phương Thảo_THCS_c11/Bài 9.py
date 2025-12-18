n = int(input("Nhập cấp của ma trận vuông (n): "))
matrix = [[0] * n for _ in range(n)]
print("Nhập các phần tử của ma trận:")
for i in range(n):
    for j in range(n):
        matrix[i][j] = int(input(f"Nhập phần tử tại vị trí [{i}][{j}]: "))
tong_cheo_phu = 0
for i in range(n):
    j = n - 1 - i
    tong_cheo_phu = tong_cheo_phu + matrix[i][j]
print("Ma trận bạn đã nhập:")
for row in matrix:
    print(row)
print("Tổng các phần tử trên đường chéo phụ là:", tong_cheo_phu)