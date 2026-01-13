def tim_so_le_lon_nhat(a, b, c):
    so_le_lon_nhat = -1 
    if a%2 != 0 : 
        so_le_lon_nhat = a 
    if b%2 != 0 :
        if b > so_le_lon_nhat: 
            so_le_lon_nhat = b
    if c%2 !=0 :
        if c > so_le_lon_nhat:
            so_le_lon_nhat = c 
    return so_le_lon_nhat
a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))
c = int(input("Nhập số nguyên c: "))
ket_qua=tim_so_le_lon_nhat(a,b,c)
print(f"Số lẻ lớn nhất là:{ket_qua} ")