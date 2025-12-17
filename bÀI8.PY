print("Dịch chuyển list")
n = int(input("Nhập số phần tử: "))
danh_sach = []

for i in range(n):
    phan_tu = input(f"Nhập phần tử thứ {i+1}: ")
    danh_sach.append(phan_tu)

k = int(input("Nhập số vị trí dịch chuyển: "))

ket_qua = [""] * n

for i in range(n):
    vi_tri_moi = (i + k) % n 
    ket_qua[vi_tri_moi] = danh_sach[i]

print(f"List sau khi dịch {k} vị trí: {ket_qua}")