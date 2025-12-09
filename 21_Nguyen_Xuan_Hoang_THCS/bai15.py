import math

def kiem_tra_so_nguyen_to(n):
    """
    Kiểm tra xem số nguyên dương n có phải là số nguyên tố hay không.
    Trả về True nếu là số nguyên tố, ngược lại trả về False.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
        
    return True

def in_so_nguyen_to_trong_khoang(a, b):
    """
    Sử dụng hàm kiem_tra_so_nguyen_to để in ra tất cả 
    các số nguyên tố trong khoảng [a, b].
    """
    danh_sach_nguyen_to = []
    if a > b:
        a, b = b, a 
    for so in range(a, b + 1):
        if kiem_tra_so_nguyen_to(so):
            danh_sach_nguyen_to.append(so)
    print(f"Các số nguyên tố trong khoảng [{a}, {b}] là:")
    if danh_sach_nguyen_to:

        print(*danh_sach_nguyen_to) 
    else:
        print("Không tìm thấy số nguyên tố nào trong khoảng này.")

so_can_kiem_tra = 103
print(f"Kiểm tra số {so_can_kiem_tra}: {kiem_tra_so_nguyen_to(so_can_kiem_tra)}") # True

print("\n--- Danh sách số nguyên tố ---")
in_so_nguyen_to_trong_khoang(100, 500)
