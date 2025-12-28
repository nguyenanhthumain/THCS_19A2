import os

# Đường dẫn file (Bạn có thể điều chỉnh tùy theo thư mục của mình)
file_path = "san_pham.txt"

# 1. Tạo tập tin san_pham.txt với nội dung mẫu (Nếu chưa có)
# Bước này giúp chương trình có dữ liệu để chạy thử ngay lập tức
mau_du_lieu = """ID, Tên sản phẩm, Giá
1, Laptop, 1200
2, Chuột máy tính, 25
3, Bàn phím, 75"""

with open(file_path, "w", encoding="utf-8") as f:
    f.write(mau_du_lieu)

print("--- Quản lý sản phẩm ---")

# 2 & 3. Yêu cầu người dùng nhập thông tin
id_can_sua = input("Nhập ID sản phẩm cần cập nhật giá: ").strip()
gia_moi = input("Nhập giá mới: ").strip()

# 4. Đọc tập tin và cập nhật danh sách
danh_sach_moi = []
found = False

try:
    with open(file_path, "r", encoding="utf-8") as f:
        # Đọc từng dòng
        lines = f.readlines()
        
        # Thêm dòng tiêu đề vào danh sách mới trước
        danh_sach_moi.append(lines[0])
        
        # Duyệt qua các dòng dữ liệu (bỏ qua dòng tiêu đề index 0)
        for i in range(1, len(lines)):
            line = lines[i].strip()
            if not line: continue # Bỏ qua dòng trống
            
            parts = line.split(", ")
            
            # Kiểm tra ID (phần tử đầu tiên)
            if parts[0] == id_can_sua:
                parts[2] = gia_moi # Cập nhật giá (phần tử thứ 3)
                line = ", ".join(parts)
                found = True
            
            danh_sach_moi.append(line + "\n")

    # 5. Ghi danh sách mới vào lại tập tin
    if found:
        with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(danh_sach_moi)
        print(f"Cập nhật thành công giá cho sản phẩm ID {id_can_sua}!")
    else:
        print(f"Không tìm thấy sản phẩm có ID {id_can_sua}.")

except Exception as e:
    print(f"Có lỗi xảy ra: {e}")