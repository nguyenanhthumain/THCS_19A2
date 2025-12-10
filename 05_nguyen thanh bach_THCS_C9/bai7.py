#HÀM PHỤ: KIỂM TRA SỐ HOÀN HẢO
def la_so_hoan_hao(n):
    if n <= 1:
        return False
    tong_uoc = 0
    for i in range(1, n):
        if n % i == 0:
            tong_uoc += i          
    return tong_uoc == n
#HÀM CHÍNH: TÍNH TỔNG CÁC SỐ HOÀN HẢO TRONG KHOẢNG
def tinh_tong_so_hoan_hao(a, b):
    tong_chung = 0  
    for n in range(a, b + 1):
        if la_so_hoan_hao(n):
            tong_chung += n            
    return tong_chung

a = int(input("Nhập số bắt đầu (a): "))
b = int(input("Nhập số kết thúc (b): "))

tong_hoan_hao = tinh_tong_so_hoan_hao(a, b)
print(f"Tổng các số hoàn hảo trong khoảng [{a}, {b}] là: {tong_hoan_hao}")