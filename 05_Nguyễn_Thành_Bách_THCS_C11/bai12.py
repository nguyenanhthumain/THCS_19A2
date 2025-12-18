A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

m, n, p = len(A), len(A[0]), len(B[0])
C = [[0]*p for _ in range(m)]
for i in range(m):
    for j in range(p):
        for k in range(n):
            C[i][j] += A[i][k] * B[k][j]
print(C)