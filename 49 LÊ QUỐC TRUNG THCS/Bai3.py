tu = int(input("nhập tử số :"))
mau = int(input("nhập mẫu số :"))
a = tu 
b = mau
while a != b :
    if a > b :
        a = a - b
else :
    b = b - a
ucln = a
tu = tu // ucln
mau = mau // ucln
print("phân số tối giản là :" , tu ,"/" , mau)