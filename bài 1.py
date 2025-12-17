s = input("Nhập chuỗi: ")
chu_cai = chu_so = dac_biet = 0
for ch in s:
if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
chu_cai += 1
elif '0' <= ch <= '9':
chu_so += 1
else:
dac_biet += 1
print(chu_cai, chu_so, dac_biet)