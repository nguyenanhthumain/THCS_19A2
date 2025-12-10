def giai_phuong_trinh_bac_nhat(a, b):
    if a != 0:  
        x = -b / a
        print(f"Nghiệm: x = {x}")
    else:  
        if b == 0:  
            print("Phương trình có vô số nghiệm")
        else:  
            print("Phương trình vô nghiệm")

print("giải phương trình bậc nhất:")
giai_phuong_trinh_bac_nhat(7,8)
