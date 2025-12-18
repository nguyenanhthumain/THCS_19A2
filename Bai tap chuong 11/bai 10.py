a = [
    [1, 2, 3],
    [4, 5, 6],
    [0, 1, 2]
]

max_tong = 0
hang_max = 0

for i in range(len(a)):
    tong = 0
    for x in a[i]:
        tong += x
    if i == 0 or tong > max_tong:
        max_tong = tong
        hang_max = i

print("Hàng có tổng lớn nhất là hàng:", hang_max)
