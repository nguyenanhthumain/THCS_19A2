d = {'A': 70, 'B': 40, 'C': 90, 'D': 20}
filtered = {}
for k, v in d.items():
    if v > 50:
        filtered[k] = v
print(filtered)