import os

# 1. Tạo một thư mục temp_files
folder_name = "temp_files"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"Đã tạo thư mục: {folder_name}")

# 2. Trong thư mục temp_files, tạo một tập tin tên file.txt
file_path = os.path.join(folder_name, "file.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write("Dữ liệu tạm thời")
print(f"Đã tạo tập tin: {file_path}")

# 3. Sử dụng os.rename() để đổi tên tập tin từ file.txt thành new_file.txt
new_file_path = os.path.join(folder_name, "new_file.txt")
os.rename(file_path, new_file_path)
print(f"Đã đổi tên thành: {new_file_path}")

# 4. Sử dụng os.rename() để di chuyển new_file.txt ra thư mục hiện tại
# Thư mục hiện tại được biểu diễn bằng tên file gốc "new_file.txt" (không có tiền tố thư mục)
final_destination = "new_file.txt"
os.rename(new_file_path, final_destination)
print(f"Đã di chuyển tập tin ra thư mục hiện tại: {final_destination}")

# 5. Sử dụng os.rmdir() để xóa thư mục temp_files
# Lưu ý: rmdir chỉ xóa được thư mục rỗng. Vì ta đã dời file đi nên thư mục giờ đã rỗng.
try:
    os.rmdir(folder_name)
    print(f"Đã xóa thư mục rỗng: {folder_name}")
except OSError as e:
    print(f"Lỗi khi xóa thư mục: {e}")