def la_so_nguyen_to(n) : 
    if n < 2 : 
        return False 
    for i in range(2,n) :
        if n % i == 0 :
            return False 
    else :
        return True
n = int(input("Nhập n : "))
snt = la_so_nguyen_to(n)
print(snt)


def in_so_nguyen_to_trong_khoang(a,b) :
    for c in range(a,b) : 
        if la_so_nguyen_to(c) : 
            print(c)
a = int(input("Nhập a : "))
b = int(input("Nhập b : "))

