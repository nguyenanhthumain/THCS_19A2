def bai12():
    print("Nhân hai ma trận")
    
    m1 = int(input("Nhập số dòng ma trận A: "))
    n1 = int(input("Nhập số cột ma trận A: "))
    
    A = []
    print("Nhập ma trận A:")
    for i in range(m1):
        hang = []
        for j in range(n1):
            so = int(input(f"  A[{i}][{j}]: "))
            hang.append(so)
        A.append(hang)
    
    m2 = int(input("Nhập số dòng ma trận B: "))
    n2 = int(input("Nhập số cột ma trận B: "))
    
    B = []
    print("Nhập ma trận B:")
    for i in range(m2):
        hang = []
        for j in range(n2):
            so = int(input(f"  B[{i}][{j}]: "))
            hang.append(so)
        B.append(hang)
    
    if n1 != m2:
        print(f"Không thể nhân: Số cột của A ({n1}) ≠ Số dòng của B ({m2})")
        return
    
    C = []
    for i in range(m1):
        hang = []
        for j in range(n2):
            tong = 0
            for k in range(n1):
                tong += A[i][k] * B[k][j]
            hang.append(tong)
        C.append(hang)
    
    print("Ma trận kết quả C = A x B:")
    for i in range(m1):
        for j in range(n2):
            print(f"{C[i][j]:6}", end=" ")
        print()

if __name__ == "__main__":
    bai12()