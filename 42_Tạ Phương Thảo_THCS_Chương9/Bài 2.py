def giai_phuong_trinh_bac_nhat(a,b):
    #a*x=-b
    if a!= 0 :
        x=(-b)/a
        print(f"phương trình có nghiệm duy nhất: {x}")
        return x
    elif a==0 and b!=0 :
        print("phuong trình vô nghiệm")
        return None
    else  :
        print("phương trình có vô số nghiệm")
        return None
a=float(input("nhập a: "))
b=float(input("nhập b: "))
ket_qua=giai_phuong_trinh_bac_nhat(a,b)



    