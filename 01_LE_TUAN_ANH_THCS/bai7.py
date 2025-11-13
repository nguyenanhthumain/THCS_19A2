# bài 7
ten_dang_nhap = input("nhập tên đăng nhập:")
mat_khau = input("nhập mật khẩu:")
if ten_dang_nhap == "admin" and mat_khau != "password123":
    print("truy cập thành công")
else: 
    print("truy cập bị từ chối")