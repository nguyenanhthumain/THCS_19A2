def kiem_tra_so_doi_xung(n):
    chuoi_goc=str(n)
    chuoi_dao_nguoc=chuoi_goc[::-1]
    if n==0:
        print("nhập vào số nguyên dương")
    elif chuoi_goc==chuoi_dao_nguoc:
        return True
    else:
        return False
n=int(input("nhập vào số n:"))
ket_qua=kiem_tra_so_doi_xung(n)
print(ket_qua)