def tim_so_le_lon_nhat(a,b,c) :
    if a%2 != 0 :
        so_le_lon_nhat=a
    if  b% 2 != 0 and b > so_le_lon_nhat :
        so_le_lon_nhat = b 
    if c %2 != 0 and c > so_le_lon_nhat :
        so_le_lon_nhat= c
    return so_le_lon_nhat
a= int(input("Nhập a : "))
b= int(input("Nhập b : "))
c= int(input("Nhập c : "))
ket_qua = tim_so_le_lon_nhat(a,b,c) 
print(f"Số lẻ lớn nhất trong {a},{b},{c} là {ket_qua}")