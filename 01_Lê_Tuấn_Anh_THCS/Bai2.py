def giai_phuong_trinh_bac_nhat(a, b):
    if a != 0:#a khác 0
        x = -b / a
        print("Pt có nghiệm x=", x)
    else:
        if b == 0:#a, b bằng 0
            print("Pt có vô số nghiệm")
        else:#a bằng 0, b khác 0
            print("Pt vô nghiệm")

a = float(input("Nhập hệ số a: "))
b = float(input("Nhập hệ số b: "))
giai_phuong_trinh_bac_nhat(a, b) # gọi hàm để chương trình lấy giá trị a, b