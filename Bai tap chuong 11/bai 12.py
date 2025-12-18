A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

m = len(A)
n = len(A[0])
p = len(B[0])

C = []

for i in range(m):
    row = []
    for j in range(p):
        tong = 0
        for k in range(n):
            tong += A[i][k] * B[k][j]
        row.append(tong)
    C.append(row)

print("Ma trận tích:")
print(C)
