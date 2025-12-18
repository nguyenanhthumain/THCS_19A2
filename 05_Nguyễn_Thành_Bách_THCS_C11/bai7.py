list = [1, 5, 7, -1, 5]
k = 6
for i in range(len(list)):
    for j in range(i + 1, len(list)):
        if list[i] + list[j] == k:
            print(f"Cặp: ({list[i]}, {list[j]})")