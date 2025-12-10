def tim_so_le_lon_nhat(a, b, c):
    max_le = -1   # giá trị đặc biệt nếu không có số lẻ
    if a % 2 != 0:
        max_le = a
    if b % 2 != 0 and b > max_le:
        max_le = b
    if c % 2 != 0 and c > max_le:
        max_le = c
    return max_le

a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
c = int(input("Nhập c: "))
print("Số lẻ lớn nhất là:", tim_so_le_lon_nhat(a, b, c))