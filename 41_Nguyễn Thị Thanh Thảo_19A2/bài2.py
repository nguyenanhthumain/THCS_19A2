with open("vanban.txt", "r", encoding="utf-8") as f:
    text = f.read()
tan_suat = {}
for tu in text.split():
    tu = tu.lower().strip(",.")  
    if tu in tan_suat:
        tan_suat[tu] += 1
    else:
        tan_suat[tu] = 1
print("Tần suất xuất hiện của mỗi từ:")
for k, v in tan_suat.items():
    print(f"{k}: {v}")
