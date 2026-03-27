n = int(input("Nhập cấp của ma trận vuông (n): "))
matrix = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        matrix[i][j] = int(input(f"Nhập phần tử [{i}][{j}]: "))
is_symmetric = True
for i in range(n):
    for j in range(i + 1, n): 
        if matrix[i][j] != matrix[j][i]:
            is_symmetric = False
            break 
    if is_symmetric == False:
        break 
print("Ma trận đã nhập:")
for row in matrix:
    print(row)
if is_symmetric:
    print("=> Đây là ma trận đối xứng.")
else:
    print("=> Đây KHÔNG phải là ma trận đối xứng.")