# Nhập tên đăng nhập và mật khẩu
username = input("Nhập tên đăng nhập: ")
password = input("Nhập mật khẩu: ")

# Kiểm tra quyền truy cập
if username == "admin" and password != "password123":
    print("Truy cập thành công!")
else:
    print("Truy cập thất bại!")
