def la_so_nguyen_to(n):
    # Số nguyên tố phải lớn hơn 1
    if n < 2:
        return False

    # Kiểm tra xem có ước số nào từ 2 đến căn bậc hai của n
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


def in_so_nguyen_to_trong_khoang(a, b):
    print(f"Cac so nguyen to tu {a} den {b} la:")

    for x in range(a, b + 1):
        if la_so_nguyen_to(x):
            print(x, end=" ")
print(la_so_nguyen_to(2))