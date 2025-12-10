def giai_phuong_trinh_bac_nhat(a,b) : 
    if a == 0 :
        if b != 0 :
            print(f"Phương trình đã cho vô nghiệm ")
        else : 
            print(f"Phương trình đã cho vô số nghiệm ")
    else :
        print(f"Nghiệm của phương trình là {-b/a}")
a= float(input("Nhập a  : "))
b= float(input("Nhập b  : "))

