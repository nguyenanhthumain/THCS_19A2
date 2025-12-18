a = [1, 2, 3, 2, 4, 1, 5, 3]

ket_qua = []

for x in a:
    da_co = False
    for y in ket_qua:
        if x == y:
            da_co = True
            break
    if not da_co:
        ket_qua.append(x)

print("Danh sách sau khi loại bỏ trùng lặp:")
print(ket_qua)
