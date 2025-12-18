d = {'a': 1, 'b': 2, 'c': 3}
reversed_d = {}
for k, v in d.items():
    reversed_d[v] = k
print(reversed_d)