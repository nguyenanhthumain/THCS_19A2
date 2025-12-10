def kiem_tra_so_doi_xung(n):
    return str(n) == str(n)[::-1]
    # str là đổi số thành chuỗi, [::-1] là đảo ngược chuỗi

n = int(input("nhập n:"))
if kiem_tra_so_doi_xung(n):
    print(n, "là số đối xứng")
else:
    print(n, "không là số đối xứng")