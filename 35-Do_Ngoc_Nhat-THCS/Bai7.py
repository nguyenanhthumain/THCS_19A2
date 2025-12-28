import os

# Thư mục gốc
base_dir = "my_project"

# Bước 1: Tạo các thư mục cần thiết
os.makedirs(os.path.join(base_dir, "src"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "docs"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)

# Bước 2: Tạo các tập tin rỗng
open(os.path.join(base_dir, "src", "main.py"), "w").close()
open(os.path.join(base_dir, "docs", "README.md"), "w").close()
open(os.path.join(base_dir, "data", "input.txt"), "w").close()

# Bước 3: In ra cấu trúc thư mục vừa tạo
print("Cấu trúc thư mục my_project:\n")

for folder in os.listdir(base_dir):
    folder_path = os.path.join(base_dir, folder)
    print(f"- {folder}/")
    
    for file in os.listdir(folder_path):
        print(f"  └── {file}")
