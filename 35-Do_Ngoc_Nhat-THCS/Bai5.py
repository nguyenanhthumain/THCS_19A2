# Nhập giá trị n và đảm bảo nó là số nguyên không âm
while True:
        n = int(input("Nhập một số nguyên không âm n: "))
        if n >= 0:
            break
        else:
            print("Lỗi: n phải là số không âm.")
#  Tính S1: 1 + 2 + ... + n
# S1 = n * (n + 1) / 2
S1 = n * (n + 1) // 2
#Tính S2: 1 * 2 * ... * (n-1)
# S2 = (n-1)!
S2 = 1
if n <= 1:
    # Nếu n=0 hoặc n=1, S2 = 1
    S2 = 1
else:
    i = 1
    while i < n: 
        S2 = S2 * i
        i = i + 1
# Tính S3: 1 - 1/2 + 1/3 - 1/4 + ... + ((-1)**n)/n
S3 = 0.0
if n > 0:
    i = 1
    while i <= n: 
        so_hang = 1 / i  
        if i % 2 != 0:
            # i lẻ: số hạng là dương
            S3 = S3 + so_hang
        else:
            # i chẵn: số hạng là âm
            S3 = S3 - so_hang   
        i = i + 1
# Tính S4: Sum_{k=0}^{n} k / (k+2)
S4 = 0.0
k = 0
while k <= n: 
    so_hang = k / (k + 2)
    S4 = S4 + so_hang
    k = k + 1
# In kết quả
print(f" Giá trị n nhập vào là: {n}")
print(f"S1 (Tổng từ 1 đến n): {S1}")
print(f"S2 (Tích từ 1 đến n-1): {S2}")
print(f"S3 (Tổng xen kẽ): {S3}")
print(f"S4 (Tổng Sigma k/(k+2)): {S4}")