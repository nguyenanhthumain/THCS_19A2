# main.py
from chuoi_utility import dao_nguoc_chuoi

# Chuỗi mẫu để kiểm tra
van_ban = "Chào mừng bạn đến với Python"

# Gọi hàm và in kết quả
ket_qua = dao_nguoc_chuoi(van_ban)

print(f"Chuỗi ban đầu: {van_ban}")
print(f"Chuỗi sau khi đảo ngược: {ket_qua}")