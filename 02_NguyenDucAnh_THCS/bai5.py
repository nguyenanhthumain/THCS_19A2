def kiem_tra_so_doi_xung(n):
    chuoi = str(n)
    return chuoi == chuoi[::-1]
n = int(input("Nhập số nguyên dương: "))
if kiem_tra_so_doi_xung(n):
    print(n, "là số đối xứng.")
else:
    print(n, "không phải là số đối xứng.")


