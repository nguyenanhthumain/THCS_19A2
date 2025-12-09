def kiem_tra_so_armstrong(n):
    s = sum(int(i)**3 for i in str(n))
    return s == n
