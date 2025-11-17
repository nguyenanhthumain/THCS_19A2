# 1
n = int(input("Nhập n: "))
S1 = 0
for i in range(1, n + 1):
    S1 += i
print("Kết quả 5.1 =", S1)

# 2
n = int(input("Nhập n: "))
S2 = 1
for i in range(1, n):
    S2 *= i
print("Kết quả 5.2 =", S2)

# 3
n = int(input("Nhập n: "))
S3 = 0
for i in range(1, n + 1):
    S3 += ((-1) ** i) / i
print("Kết quả 5.3 =", S3)

# 4
n = int(input("nhập n:"))
S4 = 0 
for k in range(0, n+1):
    S4 += k / (k + 2)
    print("S4 =", S4)

