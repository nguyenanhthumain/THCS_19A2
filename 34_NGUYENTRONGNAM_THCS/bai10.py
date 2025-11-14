luong = int(input("luong cua ban :"))
if luong > 22:
    tienthuong = (luong * 0,1) + luong
    print(tienthuong)
else :
    luong = luong - (luong * 0.05 )
    print(luong)