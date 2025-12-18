m = int(input("Nhập số dòng của ma trận A: "))
n = int(input("Nhập số cột của ma trận A: "))
A = []
for i in range(m):
    row = []
    for j in range(n):
        x = int(input(f"Nhập A[{i}][{j}]: "))
        row.append(x)
    A.append(row)
p = int(input("Nhập số dòng của ma trận B: "))
q = int(input("Nhập số cột của ma trận B: "))
B = []
for i in range(p):
    row = []
    for j in range(q):
        x = int(input(f"Nhập B[{i}][{j}]: "))
        row.append(x)
    B.append(row)
if n != p:
    print("Không thể nhân hai ma trận này!")
else:
    C = []
    for i in range(m):
        row = []
        for j in range(q):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            row.append(s)
        C.append(row)
    print("Ma trận tích C:")
    for i in range(m):
        for j in range(q):
            print(C[i][j], end=" ")
        print()
