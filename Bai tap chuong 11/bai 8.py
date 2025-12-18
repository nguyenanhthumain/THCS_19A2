a = [1, 2, 3, 4, 5]
k = int(input("Nhập k: "))

n = len(a)

# nếu k lớn hơn độ dài danh sách
k = k % n

for _ in range(k):
    last = a[-1]      # lấy phần tử cuối
    i = n - 1
    while i > 0:
        a[i] = a[i - 1]
        i -= 1
    a[0] = last       # đưa phần tử cuối lên đầu

print("Danh sách sau khi dịch chuyển:")
print(a)
