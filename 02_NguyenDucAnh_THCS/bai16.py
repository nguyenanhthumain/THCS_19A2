s = input("Nhập chuỗi: ")

tan_suat = {}

i = 0
while i < len(s):
    ch = s[i]

    if ch in tan_suat:
        tan_suat[ch] = tan_suat[ch] + 1
    else:
        tan_suat[ch] = 1

    i += 1

print("Tần suất xuất hiện của các ký tự:")
for key in tan_suat:
    print(key, ":", tan_suat[key])
