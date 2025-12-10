def la_so_nguyen_to(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
        return True
n=int(input("nhập n:"))
if la_so_nguyen_to(n):
    print(n,"là số nguyên tố")
else:
    print(n,"không là số nguyên tố")
    for n in range(100,501):
        if la_so_nguyen_to(n)==True:
            print(n)