n = int(input("Nhập số lượng phần tử của list: "))
lst = []
for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    lst.append(x)
k = int(input("Nhập số vị trí cần dịch sang phải k: "))
k = k % n
lst = lst[-k:] + lst[:-k]
print("List sau khi dịch chuyển:", lst)

