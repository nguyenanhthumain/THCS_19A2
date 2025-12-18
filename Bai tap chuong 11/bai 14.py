A = {1, 2, 3, 4}
B = {3, 4, 5}

A_tru_B = set()
B_tru_A = set()
giao = set()
hop = set()

for x in A:
    hop.add(x)
    if x in B:
        giao.add(x)
    else:
        A_tru_B.add(x)

for x in B:
    hop.add(x)
    if x not in A:
        B_tru_A.add(x)

print("A - B:", A_tru_B)
print("B - A:", B_tru_A)
print("Giao:", giao)
print("Hợp:", hop)
