def kiem_tra_so_armstrong(n):
    chuoi_so = str(n)
    tong = 0
    for chu_so in chuoi_so:
        so = int(chu_so)  
        lap_phuong = so ** 3  
        tong += lap_phuong  
    if tong == n:
        return True
    else:
        return False
    
print(" Kiểm tra số Armstrong")
print(f"153 có phải số Armstrong? {kiem_tra_so_armstrong(153)}") 


