n = int(input("Nhập số sinh viên: "))
sv = {}

for i in range(n):
    ten = input("Nhập tên: ")
    diem = int(input("Nhập điểm: "))
    sv[ten] = diem

nhom = {}

for ten in sv:
    diem = sv[ten]
    if diem in nhom:
        nhom[diem].append(ten)
    else:
        nhom[diem] = [ten]

print("Nhóm theo điểm:")
for d in nhom:
    print(d, ":", nhom[d])