a = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(a)
tong = 0

for i in range(n):
    tong = tong + a[i][n - 1 - i]

print("Tổng các phần tử trên đường chéo phụ là:", tong)
