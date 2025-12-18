m = int(input("Hàng A: "))
n = int(input("Cột A: "))
A = []
for i in range(m):
    row = []
    for j in range(n):
        row.append(int(input()))
    A.append(row)

p = int(input("Hàng B: "))
q = int(input("Cột B: "))

B = []
for i in range(p):
    row = []
    for j in range(q):
        row.append(int(input()))
    B.append(row)

if n != p:
    print("Không nhân được")
else:
    for i in range(m):
        for j in range(q):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            print(s, end=" ")
        print()