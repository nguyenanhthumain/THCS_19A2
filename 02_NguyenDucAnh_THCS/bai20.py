n = int(input("Nhập số cặp key-value: "))
dic = {}
i = 0
while i < n:
    key = input("Nhập key: ")
    value = int(input("Nhập value: "))
    dic[key] = value
    i += 1
keys = []
values = []

for k in dic:
    keys.append(k)
    values.append(dic[k])
i = 0
while i < len(values):
    j = i + 1
    while j < len(values):
        if values[i] > values[j]:
            # Đổi value
            temp = values[i]
            values[i] = values[j]
            values[j] = temp
            temp = keys[i]
            keys[i] = keys[j]
            keys[j] = temp
        j += 1
    i += 1
print("Dictionary sau khi sắp xếp theo value tăng dần:")
i = 0
while i < len(keys):
    print(keys[i], ":", values[i])
    i += 1
