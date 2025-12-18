a = [1, 2, 3, 4, 5, 6]
k = int(input("Nhập tổng cần tìm: "))

print("Các cặp số có tổng bằng", k, "là:")

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == k:
            print(a[i], a[j])
