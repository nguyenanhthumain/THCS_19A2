def tim_so_le_lon_nhat(a, b, c):
    so_le = []
    
    if a % 2 != 0:
        so_le.append(a)
    if b % 2 != 0:
        so_le.append(b)
    if c % 2 != 0:
        so_le.append(c)
        
    if not so_le:
        return -1
    else:
        return max(so_le)

a = int(input("Nhập số thứ nhất (a): "))
b = int(input("Nhập số thứ hai (b): "))
c = int(input("Nhập số thứ ba (c): "))

so_le_max = tim_so_le_lon_nhat(a,b,c)

if so_le_max == -1:
    print("Không có số lẻ nào trong ba số đã nhập.")
else:
    print(f"Số lẻ lớn nhất trong ba số là: {so_le_max}")