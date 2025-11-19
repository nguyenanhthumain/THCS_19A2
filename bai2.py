def tim_ucln(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        du = a % b  
        a = b       
        b = du      
    return a 
print("tìm UCLN")
so1 = int(input("Nhập số thứ nhất: "))
so2 = int(input("Nhập số thứ hai: "))
ket_qua = tim_ucln(so1, so2)
print(f"Ước chung lớn nhất là: {ket_qua}")