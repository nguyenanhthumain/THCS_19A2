# --- CHƯƠNG TRÌNH TÌM TẤT CẢ SỐ NGUYÊN TỐ NHỎ HƠN N ---

## BƯỚC 1: NHẬP SỐ N
print("--- TÌM CÁC SỐ NGUYÊN TỐ ---")

while True:
    try:
        # Nhập vào số n (giới hạn trên)
        n_str = input("Nhập vào số nguyên n (n > 1): ").strip()
        n = int(n_str)
        
        if n <= 1:
            print("Vui lòng nhập số nguyên n lớn hơn 1.")
        else:
            break
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")

# --- BƯỚC 2: HÀM KIỂM TRA SỐ NGUYÊN TỐ  ---
# def cho chức năng kiểm tra.
def is_prime(k):
    #Kiểm tra xem một số nguyên k có phải là số nguyên tố hay không.
    if k <= 1:
        return False
    
    # Kiểm tra từ 2 cho đến căn bậc hai của k. 
    # vòng lặp với điều kiện i * i <= k.
    
    i = 2
    # Vòng lặp WHILE để kiểm tra tính chia hết
    while i * i <= k:
        if k % i == 0:
            # Nếu k chia hết cho i, k không phải là số nguyên tố
            return False
        i = i + 1
        
    # Nếu vòng lặp kết thúc mà không tìm thấy ước số nào khác 1 và k, thì k là số nguyên tố
    return True

# --- BƯỚC 3: TÌM VÀ IN CÁC SỐ NGUYÊN TỐ ---

prime_numbers = [] # Danh sách để lưu các số nguyên tố tìm được
current_number = 2 # Bắt đầu kiểm tra từ số 2

print("-" * 45)
print(f"Các số nguyên tố nhỏ hơn {n} là:")

# Vòng lặp WHILE để duyệt qua các số từ 2 đến n-1
while current_number < n:
    
    # Gọi hàm kiểm tra
    if is_prime(current_number):
        # Nếu là số nguyên tố, thêm vào danh sách và in ra
        prime_numbers.append(current_number)
        print(current_number, end=" ") # In trên cùng một dòng, cách nhau bằng dấu cách
        
    current_number = current_number + 1 # Tăng số lên 1 để kiểm tra tiếp

# --- BƯỚC 4: KẾT THÚC ---
print("\n" + "-" * 45)
if len(prime_numbers) == 0:
    print(f"Không có số nguyên tố nào nhỏ hơn {n}.")
else:
    print(f"Tổng cộng có {len(prime_numbers)} số nguyên tố.")