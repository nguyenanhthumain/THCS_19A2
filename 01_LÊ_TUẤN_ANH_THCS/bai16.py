s = input("Nhập chuỗi: ")
dem = {}

for ch in s:
    if ch in dem:
        dem[ch] += 1
    else:
        dem[ch] = 1

print("Tần suất ký tự:")
for k in dem:
    print(k, ":", dem[k])