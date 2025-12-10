def kiem_tra_so_armstrong(n) :
    tong = 0 
    x =  n 
    while x > 0 :
        chu_so = x % 10
        tong += chu_so**3
        x //= 10
    return tong == n 

n = int(input("Nhập n : "))
ket_qua = kiem_tra_so_armstrong(n)
print(ket_qua)