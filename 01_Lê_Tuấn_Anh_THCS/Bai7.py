def la_so_hoan_hao(n):
    tong = 0
    for i in range(1, n):
        if n % i == 0:
            tong += i
    return tong == n
# số hoàn hảo là tổng các ước nhỏ hơn hoặc bằng chính nó
def tinh_tong_so_hoan_hao(a, b):
    tong = 0
    for n in range(a, b):
        if la_so_hoan_hao(n):
            tong += n
    return tong

a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
print("Tổng các số hoàn hảo là:", tinh_tong_so_hoan_hao(a, b))
