def tinh_tong_chu_so(n):
    """
    Sử dụng đệ quy để tính tổng các chữ số của một số nguyên dương n.

    Args:
        n (int): Số nguyên dương.

    Returns:
        int: Tổng các chữ số của n.
    """

    if n < 0:
        n = abs(n) 
    elif n == 0:
        return 0
    if n < 10:
        return n
    return (n % 10) + tinh_tong_chu_so(n // 10)
tong1 = tinh_tong_chu_so(234)
print(f"Tổng chữ số của 234 là: {tong1}")