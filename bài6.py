print("Tổng chẵn, tổng lẻ")
n = int(input("Nhập số phần tử: "))
danh_sach = []

for i in range(n):
    so = int(input(f"Nhập số thứ {i+1}: "))
    danh_sach.append(so)

tong_chan = 0
tong_le = 0

for so in danh_sach:
    if so % 2 == 0: 
        tong_chan += so
    else:  
        tong_le += so

print(f"Tổng số chẵn: {tong_chan}")
print(f"Tổng số lẻ: {tong_le}")