A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
hieu_A_B = {x for x in A if x not in B}
hieu_B_A = {x for x in B if x not in A}
giao = {x for x in A if x in B}
hop = {x for x in A}
for x in B: hop.add(x)

print(f"A-B: {hieu_A_B}, B-A: {hieu_B_A}, Giao: {giao}, Hợp: {hop}")