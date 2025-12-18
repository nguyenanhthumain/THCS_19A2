n = int(input("Nhập số lượng phần tử: "))
a = []
for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i+1}: "))
    a.append(x)
ket_qua = []
for x in a:
    if x not in ket_qua:
        ket_qua.append(x)
print("Danh sách sau khi loại bỏ phần tử trùng lặp:")
print(ket_qua)
