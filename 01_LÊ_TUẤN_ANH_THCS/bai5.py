n = int(input("Nhập số phần tử: "))
a = []

for i in range(n):
    a.append(int(input("Nhập số: ")))

ket_qua = []

for x in a:
    ton_tai = False
    for y in ket_qua:
        if x == y:
            ton_tai = True
            break
    if not ton_tai:
        ket_qua.append(x)

print("Danh sách sau khi loại trùng:")
for x in ket_qua:
    print(x, end=" ")