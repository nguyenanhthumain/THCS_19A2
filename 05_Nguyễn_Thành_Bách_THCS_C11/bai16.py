s = "hello apple"
dic = {}
for char in s:
    if char in dic:
        dic[char] += 1
    else:
        dic[char] = 1
print(dic)