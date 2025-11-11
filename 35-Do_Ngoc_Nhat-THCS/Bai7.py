# Nhập tên đăng nhập và mật khẩu
ten_dang_nhap = input("Nhập tên đăng nhập: ")
mat_khau = input("Nhập mật khẩu: ")
# Kiểm tra quyền truy cập
cap_truy_cap = (ten_dang_nhap == "admin") and (mat_khau != "password123")
# In kết quả cấp quyền truy cập
print(f"Cấp quyền truy cập: {cap_truy_cap} ")