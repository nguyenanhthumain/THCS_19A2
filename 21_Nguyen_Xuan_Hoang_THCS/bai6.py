# câu a
import math

def la_so_nguyen_to(n):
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
print(f"7 là số nguyên tố? {la_so_nguyen_to(7)}")





#câu b
def in_so_nguyen_to_trong_khoang(a, b):
    """
    In ra tất cả các số nguyên tố trong khoảng [a, b] (bao gồm a và b).

    Args:
        a (int): Số nguyên bắt đầu của khoảng.
        b (int): Số nguyên kết thúc của khoảng.
    """
    print(f"Các số nguyên tố trong khoảng từ {a} đến {b} là:")
    if a > b:
        a, b = b, a 
        
    tim_thay = False
    for so in range(a, b + 1):
        if la_so_nguyen_to(so):
            print(so, end=" ")
            tim_thay = True
            
    if not tim_thay:
        print("Không có số nguyên tố nào trong khoảng này.")
    else:
        print()
in_so_nguyen_to_trong_khoang(90, 96)
in_so_nguyen_to_trong_khoang(10, 50)
