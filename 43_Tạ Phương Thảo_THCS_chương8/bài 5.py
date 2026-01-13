import math

# --- CHƯƠNG TRÌNH TÍNH TỔNG VÀ TÍCH ---

## BƯỚC 1: NHẬP SỐ N
print("--- TÍNH CÁC BIỂU THỨC TỔNG VÀ TÍCH ---")

while True:
    try:
        # Nhập vào số nguyên n (cần n >= 1 để các biểu thức có nghĩa)
        n_str = input("Nhập vào số nguyên dương n (n >= 1): ").strip()
        n = int(n_str)
        
        if n < 1:
            print("Vui lòng nhập số nguyên dương n lớn hơn hoặc bằng 1.")
        else:
            break
    except ValueError:
        print("Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")

# --- BƯỚC 2: TÍNH TOÁN CÁC BIỂU THỨC ---

# Khởi tạo các biến tổng/tích
s1 = 0
s2 = 1 # Tích phải bắt đầu bằng 1
s3 = 0.0 # Tổng chuỗi luân phiên, dùng số thực để tính toán chính xác
s4 = 0.0 # Tổng chuỗi phân số, dùng số thực

# 1. TÍNH S1, S2, S3, S4 TRONG MỘT VÒNG LẶP CHUNG (Duyệt k từ 1 đến n)
# S1: Tổng các số từ 1 đến n
# S2: Tích từ 1 đến n-1 (Nếu n=1, tích là 1)
# S3: Chuỗi luân phiên 1 - 1/2 + 1/3 - ...
# S4: Tổng Sigma từ k=0 đến n

# Biểu thức S2: Tích từ 1 đến n-1. Ta tính tích từ 1 đến n-1
# Biểu thức S4: Bắt đầu từ k=0.

# Ta tách ra hai vòng lặp để xử lý chính xác chỉ số k:

## 1.1. Vòng lặp tính S1, S2, S3 (Duyệt i từ 1 đến n)
for i in range(1, n + 1):
    
    # Tính S1: S1 = 1 + 2 + ... + n
    s1 = s1 + i
    
    # Tính S2: Tích 1*2*...*(n-1). 
    # Ta chỉ nhân khi i nhỏ hơn n.
    if i < n:
        s2 = s2 * i
    
    # Tính S3: S3 = 1 - 1/2 + 1/3 - ... + ((-1)**(i+1))/i (Điều chỉnh chỉ số)
    # Ghi chú: Công thức S3 trong đề: + ((-1)**n)/n
    # Ta hiểu: dấu của số hạng i là (-1)**(i+1) / i (vì 1 là số hạng dương, i=1)
    
    term_s3 = ((-1)**(i + 1)) / i
    s3 = s3 + term_s3

# 2. TÍNH S4 (Duyệt k từ 0 đến n)
# S4: Sigma từ k=0 đến n của k/(k+2)
for k in range(0, n + 1):
    
    # Trường hợp k=0: k/(k+2) = 0/2 = 0
    # Trường hợp k > 0: k/(k+2)
    term_s4 = k / (k + 2)
    s4 = s4 + term_s4

# --- BƯỚC 3: IN KẾT QUẢ ---
print("\n" + "=" * 50)
print("             KẾT QUẢ TÍNH TOÁN")
print("=" * 50)

# S1
# Ghi chú: Có thể dùng công thức toán học S1 = n * (n + 1) / 2
s1_math = n * (n + 1) // 2
print(f"S1 = 1 + 2 + ... + {n}")
print(f"   Kết quả: {s1} (Kiểm tra công thức: {s1_math})")

# S2
# Ghi chú: S2 = 1 * 2 * ... * (n-1) = (n-1)!
if n > 1:
    s2_math = math.factorial(n - 1)
    print(f"\nS2 = 1 * 2 * 3 * ... * ({n}-1) = ({n-1})!")
    print(f"   Kết quả: {s2} (Kiểm tra công thức: {s2_math})")
else: # n = 1
    print(f"\nS2 = 1 * 2 * 3 * ... * ({n}-1). Nếu n=1, S2 = 1 (Tích rỗng).")
    print(f"   Kết quả: {s2}")
    
# S3
print(f"\nS3 = 1 - 1/2 + 1/3 - 1/4 + ... + ((-1)**(n+1))/n")
print(f"   Kết quả: {s3:.6f}") # Làm tròn 6 chữ số thập phân

# S4
print(f"\nS4 = Sigma[k=0..{n}] (k / (k+2))")
print(f"   Kết quả: {s4:.6f}") # Làm tròn 6 chữ số thập phân
