a = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
]

n = len(a)
don_vi = True

for i in range(n):
    if len(a[i]) != n:
        don_vi = False
    for j in range(n):
        if i == j and a[i][j] != 1:
            don_vi = False
        if i != j and a[i][j] != 0:
            don_vi = False

if don_vi:
    print("Ma trận đơn vị")
else:
    print("Không phải ma trận đơn vị")
