def bai14():
    print("Phép toán trên set")
    
    nA = int(input("Nhập số phần tử của A: "))
    A = []
    for i in range(nA):
        phan_tu = input(f"  Phần tử A thứ {i+1}: ")
        A.append(phan_tu)
    
    nB = int(input("Nhập số phần tử của B: "))
    B = []
    for i in range(nB):
        phan_tu = input(f"  Phần tử B thứ {i+1}: ")
        B.append(phan_tu)
    
    A_tru_B = []
    for phan_tu in A:
        co_trong_B = False
        for item in B:
            if item == phan_tu:
                co_trong_B = True
                break
        if not co_trong_B:
            A_tru_B.append(phan_tu)
    
    B_tru_A = []
    for phan_tu in B:
        co_trong_A = False
        for item in A:
            if item == phan_tu:
                co_trong_A = True
                break
        if not co_trong_A:
            B_tru_A.append(phan_tu)
    
    A_giao_B = []
    for phan_tu in A:
        for item in B:
            if item == phan_tu:
                A_giao_B.append(phan_tu)
                break
    
    A_hop_B = []
    for phan_tu in A:
        A_hop_B.append(phan_tu)
    for phan_tu in B:
        co_trong_A = False
        for item in A:
            if item == phan_tu:
                co_trong_A = True
                break
        if not co_trong_A:
            A_hop_B.append(phan_tu)
    
    print(f"\nA - B (chỉ thuộc A): {A_tru_B}")
    print(f"B - A (chỉ thuộc B): {B_tru_A}")
    print(f"A giao B (giao): {A_giao_B}")
    print(f"A hop B (hợp): {A_hop_B}")

if __name__ == "__main__":
    bai14()