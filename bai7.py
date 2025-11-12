# Nhập tên đăng nhập và mật khẩu từ bàn phím 
ten_dang_nhap = input("Nhap ten dang nhap:  ")
mat_khau = input("Nhap mat khau: ")
# Kiểm tra quyền truy cập 
quyen_truy_cap = (ten_dang_nhap == "admin") and (mat_khau != "password123")
# In ra kết quả quyền truy cập
print(f"Ket qua quyen truy cap : {quyen_truy_cap}")


PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai7.py
Nhap ten dang nhap:  admin
Nhap mat khau: 1
Ket qua quyen truy cap : True
PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai7.py
Nhap ten dang nhap:  admin
Nhap mat khau: password123
Ket qua quyen truy cap : False
PS C:\Users\ASUS\OneDrive\demo>
