d = {'a': 10, 'b': 25, 'c': 15}

max_key = None
max_val = 0

for k in d:
    if max_key is None or d[k] > max_val:
        max_val = d[k]
        max_key = k

print("Key có giá trị lớn nhất:", max_key)
