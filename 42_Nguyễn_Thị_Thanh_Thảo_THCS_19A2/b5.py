def kiem_tra_so_doi_xung(n):
    so_ban_dau=n
    so_dao_nguoc=0
    while n>0:
        chu_so=so_ban_dau%10
        so_dao_nguoc=so_dao_nguoc*10+chu_so
        so_ban_dau//=10
    return so_dao_nguoc==n
x=int(input("nhap so:"))
kqua=kiem_tra_so_doi_xung(x)
print(kqua)