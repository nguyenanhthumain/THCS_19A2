a = [1, 2, 3, 4, 5, 6, 7]

tong_chan = 0
tong_le = 0

for x in a:
    if x % 2 == 0:
        tong_chan = tong_chan + x
    else:
        tong_le = tong_le + x

print("Tổng các số chẵn:", tong_chan)
print("Tổng các số lẻ:", tong_le)
