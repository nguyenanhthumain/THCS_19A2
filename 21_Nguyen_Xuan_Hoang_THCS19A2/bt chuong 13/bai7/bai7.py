import os

# 1. Sử dụng os.makedirs() để tạo cấu trúc thư mục lồng nhau
# Chế độ exist_ok=True giúp chương trình không bị lỗi nếu thư mục đã tồn tại
directories = [
    'my_project/src',
    'my_project/docs',
    'my_project/data'
]

print("--- Đang tạo cấu trúc thư mục ---")
for folder in directories:
    os.makedirs(folder, exist_ok=True)
    print(f"Đã tạo: {folder}")

# 2. Sử dụng open() để tạo các tập tin rỗng
# Chế độ 'w' sẽ tạo file mới nếu chưa có
files = {
    'my_project/src/main.py': '# File mã nguồn chính',
    'my_project/docs/README.md': '# Tài liệu hướng dẫn',
    'my_project/data/input.txt': '' # File dữ liệu rỗng
}

print("\n--- Đang tạo các tập tin ---")
for file_path, content in files.items():
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Đã tạo file: {file_path}")

# 3. Sử dụng os.listdir() để in ra cấu trúc vừa tạo
print("\n--- Kiểm tra cấu trúc thư mục (my_project) ---")
def list_structure(startpath):
    for root, dirs, files in os.walk(startpath):
        level = root.replace(startpath, '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f"{indent}[Thư mục] {os.path.basename(root)}/")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f"{subindent}[Tệp tin] {f}")

# Gọi hàm để in ra cấu trúc hình cây
list_structure('my_project')