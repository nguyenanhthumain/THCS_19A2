n = int(input("Nhập số phần tử: "))
d = {}

for i in range(n):
    key = input("Nhập key: ")
    value = input("Nhập value: ")
    d[key] = value

dao = {}

for k in d:
    dao[d[k]] = k

print("Dictionary sau khi đảo:")
for k in dao:
    print(k, ":", dao[k])