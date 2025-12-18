lst = [1, 2, 3, 4, 5]
k = int(input("Nhập k: "))
n = len(lst)
k = k % n
res = [0] * n
for i in range(n):
    new_pos = (i + k) % n
    res[new_pos] = lst[i]
print(res)