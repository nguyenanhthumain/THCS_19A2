
du_lieu = """ID, Tên sản phẩm, Giá
1, Laptop, 1200
2, Chuột máy tính, 25
3, Bàn phím, 75
"""

with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.write(du_lieu)
id_can_sua = input("Nhập ID sản phẩm cần cập nhật giá: ")
gia_moi = input("Nhập giá mới: ")
dong_moi = []
with open("san_pham.txt", "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith(id_can_sua + ","):
            parts = line.split(", ")
            parts[-1] = gia_moi + "\n"
            line = ", ".join(parts)
        dong_moi.append(line)
with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.writelines(dong_moi)

print("Đã cập nhật giá sản phẩm!")
