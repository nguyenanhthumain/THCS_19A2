def kiem_tra_so_doi_xung(n):
    chuoi_so = str(n)
    chuoi_dao_nguoc = chuoi_so[::-1] 
    if chuoi_so == chuoi_dao_nguoc:
        return True
    else:
        return False
print("kiểm tra số đối xứng")
print(f"121 có đối xứng? {kiem_tra_so_doi_xung(121)}")  
print(f"123 có đối xứng? {kiem_tra_so_doi_xung(123)}")  