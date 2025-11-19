t = int(input("Nhập tử số: "))
m = int(input("Nhập mẫu số: "))
a = abs(t)
b = abs(m)
while b != 0:
    temp = b
    b = a % b
    a = temp

ucln = a
t = t // ucln
m = m // ucln

print("Phân số tối giản:", t, "/", m)
