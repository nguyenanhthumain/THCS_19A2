def kiem_tra_so_armstrong(n):
    """
    Kiểm tra xem một số nguyên dương n có phải là số Armstrong bậc 3 hay không.

    Args:
        n (int): Số nguyên dương cần kiểm tra.

    Returns:
        bool: True nếu là số Armstrong, False nếu không.
    """
    if not isinstance(n, int) or n <= 0:
        print("Lỗi: Đầu vào phải là một số nguyên dương.")
        return False
    so_goc = n
    tong_luy_thua = 0
    temp_n = n
    
    while temp_n > 0:
        chu_so = temp_n % 10
        tong_luy_thua += chu_so ** 3
        temp_n //= 10
    return tong_luy_thua == so_goc
print(f"{kiem_tra_so_armstrong(207)}")