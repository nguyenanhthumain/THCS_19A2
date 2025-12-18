n = int(input("Nhập kích thước ma trận vuông n: "))

a = []
i = 0
while i < n:
    hang = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử [" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)
        j += 1
    a.append(hang)
    i += 1

la_don_vi = True
i = 0
while i < n:
    j = 0
    while j < n:
        if i == j:
            if a[i][j] != 1:
                la_don_vi = False
                break
        else:
            if a[i][j] != 0:
                la_don_vi = False
                break
        j += 1
    if not la_don_vi:
        break
    i += 1

if la_don_vi:
    print("Ma trận là ma trận đơn vị")
else:
    print("Ma trận không phải là ma trận đơn vị")
