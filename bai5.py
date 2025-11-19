n = int(input("Nhập n: "))
s = 0
for i in range(1, n+1):
    s += i
s2 = 1
for i in range(1, n+1):
    s2 *= i
s3 = 0
for i in range(1, n+1):
    s3 += ((-1)**(i+1)) / i

print("s  =", s)
print("s2 =", s2)
print("s3 =", s3)
