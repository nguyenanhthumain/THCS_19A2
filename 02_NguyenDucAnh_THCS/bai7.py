def la_so_hoan_hao(n):
    tong = 0

    # Tính tổng các ước số dương nhỏ hơn n
    for i in range(1, n):
        if n % i == 0:
            tong += i

    return tong == n

def tong_so_hoan_hao(a, b):
    tong_ket_qua = 0

    for x in range(a, b + 1):
        if la_so_hoan_hao(x):
            tong_ket_qua += x

    return tong_ket_qua
print(tong_so_hoan_hao(1,50))