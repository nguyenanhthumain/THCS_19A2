def tinh_trung_binh_cong(a,b,c):
    #tính trung bình cộng
    return (a+b+c)/3

a = float(input("nhập a:"))
b = float(input("nhập b:"))
c = float(input("nhập c:"))
tbc = tinh_trung_binh_cong(a, b, c)
print("giá trị trung bình cộng là:", tbc)
