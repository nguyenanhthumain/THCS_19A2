def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: 
            return False
    return True

def in_so_nguyen_to_trong_khoang(a, b):
    """
    In tất cả số nguyên tố từ a đến b
    """
    print(f"Số nguyên tố từ {a} đến {b}:")
    for num in range(a, b + 1):
        if la_so_nguyen_to(num):
            print(num, end=" ")
    print()  
print("số nguyên tố")
print(f"7 có phải nguyên tố? {la_so_nguyen_to(7)}")
in_so_nguyen_to_trong_khoang(10, 30)