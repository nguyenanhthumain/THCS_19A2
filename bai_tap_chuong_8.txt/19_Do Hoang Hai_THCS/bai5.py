import math

def tinh_S1(n):
    """
    Tính S1 = 1 + 2 + 3 + ... + n
    Sử dụng công thức cấp số cộng: n * (n + 1) / 2
    """
    if n <= 0:
        return 0
    return n * (n + 1) // 2

def tinh_S2(n):
    """
    Tính S2 = 1 * 2 * 3 * ... * (n-1)
    Đây là (n-1) giai thừa.
    """
    if n <= 1:
        # 0! = 1, nên (1-1)! = 1
        return 1
    # Sử dụng hàm math.factorial để tính giai thừa (n-1)!
    return math.factorial(n - 1)

def tinh_S3(n):
    """
    Tính S3 = 1 - 1/2 + 1/3 - 1/4 + ... + ((-1)**(n+1))/n
    Sử dụng vòng lặp để tính tổng chuỗi đan dấu.
    """
    tong_s3 = 0
    for k in range(1, n + 1):
        # (-1)**(k+1) tạo ra dấu đan xen: +1, -1, +1, -1, ...
        so_hang = ((-1)**(k + 1)) / k
        tong_s3 += so_hang
    return tong_s3

def tinh_S4(n):
    """
    Tính S4 = Sum(k / (k + 2)) từ k=0 đến n
    Sử dụng vòng lặp để tính tổng.
    """
    tong_s4 = 0
    # Lặp từ k = 0 đến n
    for k in range(n + 1):
        # k + 2 luôn > 0, nên không cần kiểm tra chia cho 0
        so_hang = k / (k + 2)
        tong_s4 += so_hang
    return tong_s4

# --- Ví dụ sử dụng chương trình ---

try:
    # Nhập giá trị n từ người dùng
    n_input = int(input("Nhập vào số nguyên dương n để tính các dãy (ví dụ: 5): "))
    
    if n_input < 0:
        print("Vui lòng nhập một số nguyên dương.")
    else:
        print(f"\n--- Kết quả cho n = {n_input} ---")
        
        # 1. Tính S1
        s1 = tinh_S1(n_input)
        print(f"S1 (1+...+n): {s1}")
        
        # 2. Tính S2
        s2 = tinh_S2(n_input)
        print(f"S2 (1*...*(n-1)): {s2}")
        
        # 3. Tính S3
        s3 = tinh_S3(n_input)
        # Sử dụng f-string với định dạng 6 chữ số thập phân cho kết quả số thực
        print(f"S3 (Tổng chuỗi đan dấu): {s3:.6f}")
        
        # 4. Tính S4
        s4 = tinh_S4(n_input)
        print(f"S4 (Tổng sigma k/(k+2)): {s4:.6f}")

except ValueError:
    print("⚠️ Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")