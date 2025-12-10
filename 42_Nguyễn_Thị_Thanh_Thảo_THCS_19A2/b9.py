def tong_chu_so(n):
    if n<0:
        n=abs(n)
    tong_chu_so=0
    while n>0:
        chu_so=n%10
        tong_chu_so+=chu_so
        n=n//10
    return tong_chu_so
n_input=int(input("nhap so nguyen duong n:"))
kqua=tong_chu_so(n_input)
print(f"\n Tong cac chu so cua {n_input} la: ",kqua)