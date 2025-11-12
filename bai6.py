# Nhập một năm từ bàn phím
nam = int(input("Nhập một năm: "))
# Tính biểu thức kiểm tra năm nhuận (trả về True hoặc False)
la_nam_nhuan = (nam % 400 == 0) or (nam % 4 == 0) and (nam % 100 != 0)
# In kết quả  
print("Kết quả kiểm tra năm nhuận là:", la_nam_nhuan)

PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai6.py
Nhập một năm: 2024
Kết quả kiểm tra năm nhuận là: True
PS C:\Users\ASUS\OneDrive\demo> & C:/Users/ASUS/AppData/Local/Programs/Python/Python314/python.exe c:/Users/ASUS/OneDrive/demo/bai6.py
Nhập một năm: 2023
Kết quả kiểm tra năm nhuận là: False
PS C:\Users\ASUS\OneDrive\demo> 
