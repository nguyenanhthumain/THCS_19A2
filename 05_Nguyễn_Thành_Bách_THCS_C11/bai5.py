lst = [1, 2, 2, 3, 4, 1, 5]
new_lst = []
for x in lst:
    found = False
    for y in new_lst:
        if x == y:
            found = True
            break
    if not found:
        new_lst += [x]
print(new_lst)