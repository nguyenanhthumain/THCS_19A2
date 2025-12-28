import os

# 1. Tạo thư mục package
package_name = "may_tinh"
if not os.path.exists(package_name):
    os.makedirs(package_name)
    print(f"Đã tạo thư mục: {package_name}")

# 2. Tạo file __init__.py (để trống)
with open(os.path.join(package_name, "__init__.py"), "w", encoding="utf-8") as f:
    pass

# 3. Tạo file co_ban.py với nội dung
co_ban_content = """def cong(a, b):
    return a + b

def tru(a, b):
    return a - b
"""
with open(os.path.join(package_name, "co_ban.py"), "w", encoding="utf-8") as f:
    f.write(co_ban_content)

# 4. Tạo file nang_cao.py với nội dung
nang_cao_content = """import math

def luy_thua(co_so, so_mu):
    return co_so ** so_mu

def can_bac_hai(so):
    return math.sqrt(so)
"""
with open(os.path.join(package_name, "nang_cao.py"), "w", encoding="utf-8") as f:
    f.write(nang_cao_content)

# 5. Tạo file su_dung.py ở bên ngoài package
su_dung_content = """from may_tinh.co_ban import cong, tru
from may_tinh.nang_cao import luy_thua, can_bac_hai

print("--- Kết quả phép tính ---")
print(f"10 + 5 = {cong(10, 5)}")
print(f"2 mũ 3 = {luy_thua(2, 3)}")
print(f"Căn bậc hai của 16 = {can_bac_hai(16)}")
"""
with open("su_dung.py", "w", encoding="utf-8") as f:
    f.write(su_dung_content)

print("Hoàn thành! Cấu trúc package đã được tạo xong.")