n = int(input("Nhập số cặp key-value: "))

data = {}

i = 0
while i < n:
    key = input("Nhập key: ")
    value = int(input("Nhập value: "))
    data[key] = value
    i += 1

first = True
max_key = None
max_value = 0

for k in data:
    if first:
        max_key = k
        max_value = data[k]
        first = False
    else:
        if data[k] > max_value:
            max_value = data[k]
            max_key = k

print("Key có giá trị lớn nhất là:", max_key)
print("Giá trị lớn nhất là:", max_value)
