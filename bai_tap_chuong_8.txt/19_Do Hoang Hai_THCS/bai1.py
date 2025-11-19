import math

def kiem_tra_so_chinh_phuong(n):
    """
    Kiểm tra xem số nguyên dương n có phải là số chính phương hay không.
    Trả về True nếu là số chính phương, False nếu không phải.
    """
    # Số chính phương là số không âm. Nếu n < 0, nó không phải số chính phương.
    if n < 0:
        return False
    
    # Lấy căn bậc hai của n
    can_bac_hai = math.sqrt(n)
    
    # Số chính phương là số có căn bậc hai là một số nguyên.
    # Ta kiểm tra xem phần thập phân của căn bậc hai có bằng 0 hay không.
    # Hoặc cách khác là kiểm tra xem căn bậc hai (sau khi làm tròn về số nguyên)
    # bình phương lên có bằng n hay không.
    
    # Cách 1: Kiểm tra phần dư khi chia cho 1 (tức là phần thập phân)
    # return can_bac_hai % 1 == 0
    
    # Cách 2: Kiểm tra sau khi chuyển về số nguyên
    # int(can_bac_hai) sẽ loại bỏ phần thập phân
    so_nguyen_can = int(can_bac_hai)
    
    # Nếu (phần nguyên của căn bậc hai) bình phương bằng số ban đầu thì đó là số chính phương
    return so_nguyen_can * so_nguyen_can == n

# --- Ví dụ sử dụng chương trình ---

# 1. Nhập số từ người dùng
try:
    so_nhap = int(input("Nhập vào một số nguyên: "))
    
    # 2. Gọi hàm để kiểm tra và in kết quả
    if kiem_tra_so_chinh_phuong(so_nhap):
        print(f"✅ Số {so_nhap} là số chính phương.")
    else:
        print(f"❌ Số {so_nhap} KHÔNG phải là số chính phương.")

except ValueError:
    print("⚠️ Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")