# Tạo file san_pham.txt
with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.write("ID, Tên sản phẩm, Giá\n")
    f.write("1, Laptop, 1200\n")
    f.write("2, Chuột máy tính, 25\n")
    f.write("3, Bàn phím, 75\n")
# Nhập ID và giá mới
id_sua = input("Nhập ID sản phẩm: ")
gia_moi = input("Nhập giá mới: ")
# Đọc toàn bộ file
with open("san_pham.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
# Danh sách lưu dữ liệu mới
lines_moi = []
for line in lines:
    if line.startswith("ID"):
        lines_moi.append(line)
        continue
    parts = line.strip().split(", ")
    if parts[0] == id_sua:
        parts[2] = gia_moi
        line = ", ".join(parts) + "\n"
    lines_moi.append(line)
# Ghi đè lại file
with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.writelines(lines_moi)
print(" Đã cập nhật giá thành công!")
