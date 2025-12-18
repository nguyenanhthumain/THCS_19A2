s = input("Nhập chuỗi: ")
res = ""
last_char = " "
for char in s:
    if char != " " or last_char != " ":
        res += char
    last_char = char
final_res = ""
start = 0
while start < len(res) and res[start] == " ": start += 1
end = len(res) - 1
while end >= 0 and res[end] == " ": end -= 1
for i in range(start, end + 1):
    final_res += res[i]
print(f"'{final_res}'")