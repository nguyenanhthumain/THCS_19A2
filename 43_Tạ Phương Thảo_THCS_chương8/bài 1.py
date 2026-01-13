def is_perfect_square_basic(n):
    if n < 0:
        return False 
    if n == 0:
        return True  

    # Bắt đầu với số nguyên kiểm tra là 1 (vì 0 đã được xử lý)
    i = 1 
    while i * i <= n:
        # Nếu tìm thấy i*i bằng n, thì n là số chính phương
        if i * i == n:
            return True, i # Trả về True và căn bậc hai (i)
        
        # Tăng i lên 1 để kiểm tra số nguyên tiếp theo
        i = i + 1 
    
    # Nếu vòng lặp kết thúc mà không tìm thấy (i*i lớn hơn n), 
    # thì n không phải là số chính phương
    return False, None

## Nhập số từ người dùng và xử lý lỗi
while True:
    try:
        # Lấy đầu vào và loại bỏ khoảng trắng thừa
        number_str = input("Nhập vào một số nguyên dương: ").strip()
        number = int(number_str) 
        
        if number < 0:
             print("Vui lòng nhập một số nguyên KHÔNG âm (0 hoặc lớn hơn 0).")
        else:
             break # Thoát vòng lặp nếu nhập số không âm hợp lệ
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")
    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")
        
# --- Kiểm tra và in kết quả ---
print("-" * 32)

# Gọi hàm kiểm tra
is_sq, root = is_perfect_square_basic(number)

if is_sq:
    print(f" Số {number} là số chính phương.")
    # Hiển thị căn bậc hai nếu có
    if root is not None:
        print(f"  ({number} = {root} * {root})")
else:
    print(f" Số {number} KHÔNG phải là số chính phương.")
