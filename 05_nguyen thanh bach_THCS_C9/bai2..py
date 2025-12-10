def giai_phuong_trinh_bac_nhat(a, b):
    if a == 0:
        if b == 0:
            print("Phương trình VÔ SỐ NGHIỆM.")
        else:
            print("Phương trình VÔ NGHIỆM.")
    else:
        x = -b / a
        print(f"Phương trình có MỘT NGHIỆM DUY NHẤT: x = {x}")
a= float(input("Nhập hệ số a: "))
b= float(input("Nhập hệ số b: "))
print(giai_phuong_trinh_bac_nhat(a,b))
