
n = int(input("Nhập số n: "))

s1 = 0
for i in range(1, n + 1):
    s1 += i

s2 = 1
for i in range(1, n):
    s2 *= i

s3 = 0
for i in range(1, n + 1):
    if i % 2 == 1:
        s3 += 1/i
    else:
        s3 -= 1/i

s4 = 0
for k in range(0, n + 1):
    s4 += k / (k + 2)

print(f"S1 = {s1}")
print(f"S2 = {s2}")
print(f"S3 = {s3}")
print(f"S4 = {s4}")