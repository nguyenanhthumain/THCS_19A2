n = int(input("Nhập số phần tử của set A: "))
A = []
i = 0
while i < n:
    x = int(input("Nhập phần tử A[" + str(i) + "]: "))
    A.append(x)
    i += 1

m = int(input("Nhập số phần tử của set B: "))
B = []
i = 0
while i < m:
    x = int(input("Nhập phần tử B[" + str(i) + "]: "))
    B.append(x)
    i += 1

A_tru_B = []
i = 0
while i < len(A):
    found = False
    j = 0
    while j < len(B):
        if A[i] == B[j]:
            found = True
            break
        j += 1
    if not found:
        A_tru_B.append(A[i])
    i += 1

B_tru_A = []
i = 0
while i < len(B):
    found = False
    j = 0
    while j < len(A):
        if B[i] == A[j]:
            found = True
            break
        j += 1
    if not found:
        B_tru_A.append(B[i])
    i += 1

giao = []
i = 0
while i < len(A):
    j = 0
    while j < len(B):
        if A[i] == B[j]:
            giao.append(A[i])
            break
        j += 1
    i += 1

print("Các phần tử thuộc A nhưng không thuộc B:", A_tru_B)
print("Các phần tử thuộc B nhưng không thuộc A:", B_tru_A)
print("Các phần tử có trong cả hai set:", giao)
