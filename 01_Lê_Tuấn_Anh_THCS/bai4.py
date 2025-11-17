n = int(input("Nhập n: "))

print("Các số nguyên tố nhỏ hơn", n, ":")

for num in range(2, n):  # duyệt từ 2 đến n-1
    prime = True  # giả sử num là số nguyên tố
    for i in range(2, num):  # kiểm tra tất cả số từ 2 đến num-1
        if num % i == 0:      # nếu num chia hết cho i
            prime = False     # không phải số nguyên tố
            break             # dừng kiểm tra tiếp
    if prime:
        print(num, end=" ")