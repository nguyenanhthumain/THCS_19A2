def tinh_tong_chu_so(n) :
    tong =0 
    for i in range(1,n) :
        tong+=i
    return tong
n= int(input("Nhập n : "))
ket_qua = tinh_tong_chu_so(n)
print(f"Tổng của các chữ số là {ket_qua}")