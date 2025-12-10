def tinh_tong_chu_so(n):
    if n < 10:
        return n
    return n % 10 + tinh_tong_chu_so(n // 10)
n = int(input("Nhập số nguyên dương n: "))

if n <= 0:
    print("n phải là số nguyên dương!")
else:
    print("Tổng các chữ số của", n, "là:", tinh_tong_chu_so(n))
