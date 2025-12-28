import os

# Bước 1: Tạo thư mục temp_files
os.mkdir("temp_files")

# Bước 2: Tạo file file.txt trong temp_files
file_cu = os.path.join("temp_files", "file.txt")
open(file_cu, "w").close()

# Bước 3: Đổi tên file.txt thành new_file.txt (vẫn trong temp_files)
file_moi = os.path.join("temp_files", "new_file.txt")
os.rename(file_cu, file_moi)

# Bước 4: Di chuyển new_file.txt ra thư mục hiện tại
os.rename(file_moi, "new_file.txt")

# Bước 5: Xóa thư mục temp_files (lúc này đã rỗng)
os.rmdir("temp_files")
print("Hoàn thành tạo, đổi tên, di chuyển file và xóa thư mục!")
