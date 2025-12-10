def kiem_tra_so_armstrong(n):
    hang_tram = n // 100
    hang_chuc = (n // 10) % 10
    hang_don_vi = n % 10
    tong = hang_tram**3 + hang_chuc**3 + hang_don_vi**3
    return tong == n
n = int(input("Nhập số nguyên dương có 3 chữ số: "))
if kiem_tra_so_armstrong(n):
    print(n, "là số Armstrong.")
else:
    print(n, "không phải là số Armstrong.")
