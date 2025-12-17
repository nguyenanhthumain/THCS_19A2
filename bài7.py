print("Tìm cặp số có tổng bằng X")
n = int(input("Nhập số phần tử: "))
danh_sach = []

for i in range(n):
    so = int(input(f"Nhập số thứ {i+1}: "))
    danh_sach.append(so)

X = int(input("Nhập giá trị X: "))

cac_cap = []

for i in range(n):
    for j in range(i+1, n):
        if danh_sach[i] + danh_sach[j] == X:
            cac_cap.append((danh_sach[i], danh_sach[j]))

print(f"Các cặp số có tổng bằng {X}: {cac_cap}")