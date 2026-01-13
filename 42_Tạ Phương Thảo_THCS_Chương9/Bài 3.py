def kiem_tra_so_armstrong(n):
    chuoi_so=str(n)
    k=len(chuoi_so)
    tong_luy_thua=0
    for Chu_So in chuoi_so:
        chu_so=int(Chu_So)
        tong_luy_thua+= chu_so**k
    if tong_luy_thua == n:
        return True
    else:
        return False
so_can_kiem_tra=int(input("Nhập vào 1 số nguyên dương để kiểm tra số armstrong:"))
if so_can_kiem_tra<=0:
    print("cần nhập 1 số nguyên dương")
elif kiem_tra_so_armstrong(so_can_kiem_tra):
    # 153=1**3+5**3+3**3
    print("là số armstrong")
else:
    #123!=1**3+2**3+3**3
    print("không phải là số armstrong")

    

