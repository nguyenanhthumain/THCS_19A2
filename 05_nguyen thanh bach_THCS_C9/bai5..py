def kiem_tra_so_doi_xung(n):
    n_goc = n
    x = n
    sn = 0
    while x !=0:
        chu_so_cuoi = x % 10
        sn = (sn * 10) + chu_so_cuoi
        x //= 10
    if sn == n_goc:
        return True
    else:
        return False
print("--- BÀI 5: KIỂM TRA SỐ ĐỐI XỨNG (PHƯƠNG PHÁP WHILE) ---")
n = int(input("Nhập một số nguyên: "))
ds = kiem_tra_so_doi_xung(n)
if ds:
    print(f"Số {n} LÀ số đối xứng.")
else:
    print(f"Số {n} KHÔNG phải là số đối xứng.")