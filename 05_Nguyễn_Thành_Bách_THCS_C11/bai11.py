matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
n = len(matrix)
is_symmetric = True
for i in range(n):
    for j in range(n):
        if matrix[i][j] != matrix[j][i]:
            is_symmetric = False
            break
print("Đối xứng:", is_symmetric)