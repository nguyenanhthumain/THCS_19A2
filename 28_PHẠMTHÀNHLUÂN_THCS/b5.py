def kiem_tra_so_doi_xung(n) :
    ban_dau = n  
    thay_doi = 0 
    while n > 0 : 
        chu_so = n % 10
        thay_doi = thay_doi*10+chu_so
        n =n // 10
    if thay_doi == ban_dau :
        return True
    else : 
        return False
n = int(input("Nhập n : "))
ket_qua = kiem_tra_so_doi_xung(n)
print(ket_qua)