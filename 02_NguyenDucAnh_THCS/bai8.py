def so_le_lon_nhat(a, b, c):
    if a == b == c:
        return -1
    lon_nhat = a
    if b > lon_nhat:
        lon_nhat = b
    if c > lon_nhat:
        lon_nhat = c
    return lon_nhat
print(so_le_lon_nhat(15,36,45))