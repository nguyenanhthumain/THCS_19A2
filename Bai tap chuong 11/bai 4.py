a = [5, 2, 9, 1, 7, 9]

# Bước 1: tìm số lớn nhất
max1 = a[0]
for x in a:
    if x > max1:
        max1 = x

# Bước 2: tìm số lớn thứ hai
max2 = a[0]
for x in a:
    if x < max1 and x > max2:
        max2 = x

print("Giá trị lớn thứ hai là:", max2)

