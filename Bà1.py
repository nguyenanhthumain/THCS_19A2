def kiem_tra_scp(n):
    if n < 0:
        return False 
    can_bac_hai = math.sqrt(n)  
    so_nguyen = int(can_bac_hai)
    if so_nguyen * so_nguyen == n:
        return True
    return False
print("kiểm tra số chính phương")
n = int(input("Nhập số cần kiểm tra: "))
if kiem_tra_scp(n):
    print(f"{n} là số chính phương.")
else:
    print(f"{n} KHÔNG phải số chính phương.")