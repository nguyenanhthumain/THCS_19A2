def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = int(input("Nhập n: "))
print(la_so_nguyen_to(n))

for i in range(100, 501):
    if la_so_nguyen_to(i):
        print(i, end=" ")
        