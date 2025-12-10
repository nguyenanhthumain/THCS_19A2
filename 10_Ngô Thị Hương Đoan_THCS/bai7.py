ten = input("Nhập tên đăng nhập: ")
mk = input("Nhập mật khẩu: ")

if ten == "admin" and mk != "password123":
    print("Truy cập được cấp quyền!")
else:
    print("Truy cập bị từ chối!")