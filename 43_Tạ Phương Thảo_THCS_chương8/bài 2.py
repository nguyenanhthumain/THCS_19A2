# --- CHƯƠNG TRÌNH TÌM ƯỚC CHUNG LỚN NHẤT (UCLN) ---

print("--- TÌM ƯỚC CHUNG LỚN NHẤT (UCLN) ---")

## BƯỚC 1: NHẬP SỐ THỨ NHẤT (num1)
while True:
    try:
        num1_str = input("Nhập vào số nguyên thứ nhất: ").strip()
        num1 = int(num1_str)
        break
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng nhập một số nguyên.")

## BƯỚC 2: NHẬP SỐ THỨ HAI (num2)
while True:
    try:
        num2_str = input("Nhập vào số nguyên thứ hai: ").strip()
        num2 = int(num2_str)
        break
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng nhập một số nguyên.")
        
# --- BƯỚC 3: XỬ LÝ VÀ TÍNH TOÁN UCLN TRỰC TIẾP ---

# Gán giá trị nhập ban đầu vào biến tạm để giữ lại giá trị gốc khi in kết quả
a = abs(num1)
b = abs(num2)

# Xử lý trường hợp đặc biệt: UCLN(x, 0) = |x|
if a == 0 and b == 0:
    gcd_result = 0
elif a == 0:
    gcd_result = b
elif b == 0:
    gcd_result = a
else:
    # Vòng lặp sẽ tiếp tục chừng nào b còn khác 0
    while b != 0:
        # Cập nhật a và b: a mới là b cũ, b mới là a cũ MOD b cũ
        # Sử dụng biến tạm (temp) để lưu giá trị của b trước khi nó bị thay đổi
        temp = b
        b = a % b  # Phép chia lấy dư
        a = temp
        
    # Khi vòng lặp kết thúc, a chính là UCLN
    gcd_result = a


# --- BƯỚC 4: IN KẾT QUẢ ---
print("-" * 32)
print(f" Ước chung lớn nhất (UCLN) của {num1} và {num2} là: {gcd_result} ")