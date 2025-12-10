def giai_phuong_trinh_bac_nhat(a,b):
    if a==0:
        if b==0:
            return"Phương trình có vô số nghiệm"
        else:
            return"Phương trình vô nghiệm"
    else:
        x=-b/a
        return f"Nghiệm của phương trình là :",{x}
a = float(input("Nhập số a:"))
b = float(input("Nhập số b:"))
print(giai_phuong_trinh_bac_nhat(a,b))
