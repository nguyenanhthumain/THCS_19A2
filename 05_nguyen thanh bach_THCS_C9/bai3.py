def kiem_tra_so_armstrong(n):
    str_n = str(n)
    tong_lap_phuong = 0
    for x in str_n:
        x_int = int(x)
        tong_lap_phuong+= x_int ** 3
    return tong_lap_phuong == n
n = int(input("Nhập một số nguyên dương: "))
if kiem_tra_so_armstrong(n):
    print(f"Kết quả: Số {n} Là số Armstrong.")
else:
    print(f"Kết quả: Số {n} KHÔNG phải là số Armstrong.")