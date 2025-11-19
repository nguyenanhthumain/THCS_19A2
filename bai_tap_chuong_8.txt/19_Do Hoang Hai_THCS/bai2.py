def ucln_euclid(a, b):
    """
    Sử dụng thuật toán Euclidean để tìm UCLN.
    Thuật toán: UCLN(a, b) = UCLN(b, a mod b). Lặp lại cho đến khi b = 0.
    """
    # Đảm bảo làm việc với giá trị tuyệt đối
    a = abs(a)
    b = abs(b)
    
    while b:
        # Cập nhật a = b, b = a % b
        a, b = b, a % b
        
    return a

# --- Ví dụ sử dụng ---
# (Phần nhập liệu và in kết quả tương tự như Cách 1)
# ...