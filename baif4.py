import math
def la_so_nguyen_to(x):
    if x < 2:
        return False
    for i in range(2, int(math.sqrt(x)) + 1):
        if x % i == 0:
            return False
    return True

def liet_ke_snt(n):
    print(f"Các số nguyên tố nhỏ hơn {n} là: ", end="")
    for i in range(2, n):
        if la_so_nguyen_to(i):
            print(i, end=" ")
    print() 
print("\n--- BÀI 4: SỐ NGUYÊN TỐ < N ---")
n = int(input("Nhập số n: "))
liet_ke_snt(n)