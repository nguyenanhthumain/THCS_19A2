n = int(input("Nhập kích thước ma trận: "))
a = []

for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input()))
    a.append(row)

la_don_vi = True

for i in range(n):
    for j in range(n):
        if i == j and a[i][j] != 1:
            la_don_vi = False
        if i != j and a[i][j] != 0:
            la_don_vi = False

if la_don_vi:
    print("Ma trận đơn vị")
else:
    print("Không phải ma trận đơn vị")