matrix = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
n = len(matrix)
is_identity = True

for row in matrix:
    if len(row) != n: is_identity = False

if is_identity:
    for i in range(n):
        for j in range(n):
            if (i == j and matrix[i][j] != 1) or (i != j and matrix[i][j] != 0):
                is_identity = False
                break
print("Ma trận đơn vị:", is_identity)