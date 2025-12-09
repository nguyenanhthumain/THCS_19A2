def kiem_tra_so_doi_xung(n):
    """
    Kiểm tra xem một số nguyên dương n có phải là số đối xứng (Palindrome) hay không.

    Args:
        n (int): Số nguyên dương cần kiểm tra.

    Returns:
        bool: True nếu là số đối xứng, False nếu không.
    """
    if not isinstance(n, int) or n <= 0:
        print("Lỗi: Đầu vào phải là một số nguyên dương.")
        return False
    so_goc = n
    so_dao_nguoc = 0
    temp_n = n
    while temp_n > 0: 
        chu_so = temp_n % 10
        so_dao_nguoc = (so_dao_nguoc * 10) + chu_so
        temp_n //= 10
    return so_dao_nguoc == so_goc
print(f"121 là số đối xứng? {kiem_tra_so_doi_xung(121)}")