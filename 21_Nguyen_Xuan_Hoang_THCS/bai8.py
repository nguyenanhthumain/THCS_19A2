def tim_so_le_lon_nhat(a, b, c):
    """
    Tìm và trả về số lẻ lớn nhất trong ba số nguyên a, b, c.
    Nếu không có số lẻ nào, trả về -1.
    """
    so_le_tim_thay = []
    if a % 2 != 0: 
        so_le_tim_thay.append(a)
    if b % 2 != 0:
        so_le_tim_thay.append(b)
    if c % 2 != 0:
        so_le_tim_thay.append(c)
    if so_le_tim_thay:
        return max(so_le_tim_thay)
    else:
        return -1
print(f" {tim_so_le_lon_nhat(5, 2, 9)}")