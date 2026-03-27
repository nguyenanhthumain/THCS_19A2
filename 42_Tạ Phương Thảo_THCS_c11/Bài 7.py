n = int(input("Nhập số lượng phần tử của danh sách: "))
target = int(input("Nhập giá trị tổng cần tìm: "))
numbers = [0] * n
for i in range(n):
    numbers[i] = int(input(f"Nhập phần tử thứ {i + 1}: "))
found=False
print(f"Danh sách đã nhập: {numbers}")
print(f"Các cặp số có tổng bằng {target} là:")
for i in range(n):
    for j in range(i + 1, n):
        if numbers[i] + numbers[j] == target:
            print(f"({numbers[i]}, {numbers[j]})")
            found=True
if found==False:
    print("không cặp nào bằng target")
