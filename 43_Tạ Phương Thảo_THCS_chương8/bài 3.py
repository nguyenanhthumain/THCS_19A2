print("--- TỐI GIẢN PHÂN SỐ (CÁCH CHI TIẾT) ---")

## BƯỚC 1: NHẬP LIỆU
while True:
    try:
        # 1.1. Nhập Tử số (numerator)
        num_str = input("Nhập vào TỬ SỐ (số nguyên): ").strip()
        num = int(num_str)
        
        # 1.2. Nhập Mẫu số (denominator)
        den_str = input("Nhập vào MẪU SỐ (số nguyên khác 0): ").strip()
        den = int(den_str)
        
        if den == 0:
            print("Lỗi: Mẫu số phải khác 0. Vui lòng nhập lại.")
        else:
            break
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")

print("-" * 45)
print(f"Phân số ban đầu là: {num}/{den}")

## BƯỚC 2: TÍNH ƯỚC CHUNG LỚN NHẤT (UCLN) - GCD
# euclidean
# 2.1. Thiết lập biến tạm và lấy giá trị tuyệt đối
# UCLN của (a, b) bằng UCLN của (|a|, |b|)
temp_a = num
if temp_a < 0:
    temp_a = -temp_a # Tương đương: temp_a = abs(num)

temp_b = den
if temp_b < 0:
    temp_b = -temp_b # Tương đương: temp_b = abs(den)

# 2.2. Xử lý trường hợp đặc biệt (nếu một trong hai số là 0)
if temp_a == 0:
    gcd_value = temp_b
elif temp_b == 0:
    # Trường hợp này không xảy ra vì mẫu số khác 0, nhưng nếu có, UCLN là tử số
    gcd_value = temp_a
else:
    # Sao chép giá trị vào biến mới để thực hiện phép lặp
    a = temp_a
    b = temp_b

    # Vòng lặp Euclidean (while b còn khác 0)
    while b != 0:
        # Tính số dư (remainder)
        remainder = a % b
        # Gán lại giá trị cho a và b
        a = b      # a mới = b cũ
        b = remainder    # b mới = số dư (remainder)
        
    # Khi vòng lặp kết thúc, a chính là UCLN
    gcd_value = a

print(f"Ước chung lớn nhất (UCLN) của tử số và mẫu số là: {gcd_value}")
print("-" * 32)

## BƯỚC 3: TỐI GIẢN PHÂN SỐ

# 3.1. Tính tử số và mẫu số đã tối giản
# Phép chia lấy nguyên (//) đảm bảo kết quả là số nguyên
simplified_num = num // gcd_value
simplified_den = den // gcd_value

# 3.2. Xử lý dấu âm (Đưa dấu âm về tử số)
# Nếu mẫu số bị âm sau khi rút gọn
if simplified_den < 0:
    
    # Đổi dấu tử số và mẫu số
    simplified_num = -simplified_num
    simplified_den = -simplified_den

# --- BƯỚC 4: IN KẾT QUẢ ---
print(f" Phân số đã tối giản là: {simplified_num}/{simplified_den} ")