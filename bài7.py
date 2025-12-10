def tinh_tong_so_hoan_hao(a, b):
    def la_so_hoan_hao(n):
        if n < 2:
            return False
        tong_uoc = 1 
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                tong_uoc += i
                if i != n // i:  
                    tong_uoc += n // i
        return tong_uoc == n
    tong = 0
    for num in range(a, b + 1):
        if la_so_hoan_hao(num):
            tong += num
    return tong
print(" số hoàn hảo")
print(f"6 có hoàn hảo? {tinh_tong_so_hoan_hao(6, 6)}")  