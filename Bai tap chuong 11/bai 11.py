a = [
    [1, 2, 3],
    [2, 4, 5],
    [3, 5, 6]
]

doi_xung = True
n = len(a)

for i in range(n):
    for j in range(n):
        if a[i][j] != a[j][i]:
            doi_xung = False

if doi_xung:
    print("Ma trận đối xứng")
else:
    print("Ma trận không đối xứng")
