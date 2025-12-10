def so_hoan_hao(n) : 
    s = 0 
    for i in range(1,n) :
        if n%i == 0 :
            s+=i
    if s == n : 
        return True
    else :
        return False


def tinh_tong_so_hoan_hao(a,b) :
    tong = 0 
    if a > b : 
        return
    for x in range(a,b+1):
        if so_hoan_hao(x):
            tong+=x
    return tong
a = int(input("Nhập a : "))
b = int(input("Nhập b : "))
kq = tinh_tong_so_hoan_hao(a,b)
print(f"Tổng số hoàn hảo từ {a} đến {b} là {kq}")