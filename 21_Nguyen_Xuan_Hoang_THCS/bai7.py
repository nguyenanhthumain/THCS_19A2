import math
def la_so_hoan_hao(n):
    """Kiểm tra xem một số có phải là số hoàn hảo hay không."""
    if n <= 1:
        return False
        
    tong_uoc = 1
    can_n = int(math.sqrt(n))
    
    for i in range(2, can_n + 1):
        if n % i == 0:
            tong_uoc += i
            uoc_bu = n // i
            if i != uoc_bu:
                tong_uoc += uoc_bu
                
    return tong_uoc == n
print(f"{la_so_hoan_hao(6)}")
def tinh_tong_so_hoan_hao(a, b):
    """Tính và trả về tổng của tất cả các số hoàn hảo trong khoảng [a, b]."""
    if a > b:
        a, b = b, a 
    tong_cac_so_hoan_hao = 0
    
    for so in range(a, b + 1):
        if la_so_hoan_hao(so):
            tong_cac_so_hoan_hao += so
            
    return tong_cac_so_hoan_hao
ket_qua = tinh_tong_so_hoan_hao(1, 100)
print(f"Tổng: {ket_qua}")