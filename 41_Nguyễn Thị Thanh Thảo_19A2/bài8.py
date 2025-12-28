import os
# 1. Tạo thư mục 
os.makedirs("temp_files", exist_ok=True)
# 2. Tạo file trong thư mmucj
with open("temp_files/file.txt", "w", encoding="utf-8") as f:
    f.write("Đây là file tạm để làm bài 8 chương 13.")
# 3. Đổi tên file
os.rename("temp_files/file.txt", "temp_files/new_file.txt")
# 4. Di chuyển new_file.txt ra ngoài thư mục (thư mục hiện tại)
os.rename("temp_files/new_file.txt", "new_file.txt")
# 5. Xóa thư mục temp_files
os.rmdir("temp_files")
# 6. In thông báo hoàn thành
print("Hoàn thành bài 8 chương 13!")
