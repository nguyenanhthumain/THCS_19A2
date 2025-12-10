def kiem_tra_so_ngto(n):
    if n<1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
        return True
n=int(input("nhập số:"))
if kiem_tra_so_ngto(n):
    print(n,"là số nguyên tố")
else:
    print(n,"không phải số nguyên tố")
def tinh_tong_so_ngto(a,b):
    tong=0
    for i in range(a,b+1):
        if kiem_tra_so_ngto(i):
            tong+=i
        return tong
a=int(input("nhập a:"))
b=int(input("nhập b:"))
print("tổng các số nguyên tố từ",a,"đến",b,"là:",tinh_tong_so_ngto(a,b))