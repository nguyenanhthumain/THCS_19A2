def la_so_hoan_hao(n):
    if n <= 1:
        return False
    tong_uoc_so_thuc_su = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            # i là ước số
            uoc_i = i
            uoc_j = n // i
            tong_uoc_so_thuc_su += uoc_i
            if uoc_i != 1 and uoc_i != uoc_j:
                tong_uoc_so_thuc_su += uoc_j
    return tong_uoc_so_thuc_su == n
def tinh_tong_so_hoan_hao(a, b):
    if a > b:
        a, b = b, a 
    tong_cac_so_hoan_hao = 0
    for n in range(a, b + 1):
        if la_so_hoan_hao(n):
            tong_cac_so_hoan_hao += n
    return tong_cac_so_hoan_hao
a = int(input("Nhập giá trị bắt đầu (a): "))
b = int(input("Nhập giá trị kết thúc (b): "))
if a > b:
    a, b = b, a 
tong_ket_qua = tinh_tong_so_hoan_hao(a, b)
print(f"Tổng các số hoàn hảo trong khoảng [{a}, {b}] là: {tong_ket_qua}")
