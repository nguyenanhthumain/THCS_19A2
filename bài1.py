print("Đếm ký tự")
chuoi = input("Nhập chuỗi: ")

dem_chu = 0
dem_so = 0
dem_db = 0

for ky_tu in chuoi:
    if ('a' <= ky_tu <= 'z') or ('A' <= ky_tu <= 'Z'):
        dem_chu += 1
    elif '0' <= ky_tu <= '9':
        dem_so += 1
    else:
        dem_db += 1

print(f"Chữ cái: {dem_chu}")
print(f"Chữ số: {dem_so}")
print(f"Ký tự đặc biệt: {dem_db}")