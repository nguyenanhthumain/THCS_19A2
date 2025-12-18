m = int(input("Nhập số hàng của ma trận A: "))
n = int(input("Nhập số cột của ma trận A: "))

A = []
i = 0
while i < m:
    hang = []
    j = 0
    while j < n:
        x = int(input("A[" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)
        j += 1
    A.append(hang)
    i += 1

n2 = int(input("Nhập số hàng của ma trận B: "))
p = int(input("Nhập số cột của ma trận B: "))

B = []
i = 0
while i < n2:
    hang = []
    j = 0
    while j < p:
        x = int(input("B[" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)
        j += 1
    B.append(hang)
    i += 1

if n != n2:
    print("Không thể nhân hai ma trận này")
else:
    
    C = []
    i = 0
    while i < m:
        hang = []
        j = 0
        while j < p:
            hang.append(0)
            j += 1
        C.append(hang)
        i += 1

    i = 0
    while i < m:
        j = 0
        while j < p:
            k = 0
            while k < n:
                C[i][j] += A[i][k] * B[k][j]
                k += 1
            j += 1
        i += 1

    print("Ma trận kết quả sau khi nhân là:")
    i = 0
    while i < m:
        j = 0
        while j < p:
            print(C[i][j], end=" ")
            j += 1
        print()
        i += 1
