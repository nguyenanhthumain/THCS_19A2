A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

A_B = []
B_A = []
giao = []
hop = []

for x in A:
    co = False
    for y in B:
        if x == y:
            co = True
    if not co:
        A_B.append(x)
    else:
        giao.append(x)

for x in B:
    co = False
    for y in A:
        if x == y:
            co = True
    if not co:
        B_A.append(x)

for x in A:
    hop.append(x)
for x in B:
    ton_tai = False
    for y in hop:
        if x == y:
            ton_tai = True
    if not ton_tai:
        hop.append(x)

print("A - B:", A_B)
print("B - A:", B_A)
print("Giao:", giao)
print("Hợp:", hop)