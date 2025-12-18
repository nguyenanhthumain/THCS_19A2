t = (1, 2, 3, 4, 5, 6)

chan = []
le = []

tong_chan = 0
tong_le = 0

for x in t:
    if x % 2 == 0:
        chan.append(x)
        tong_chan += x
    else:
        le.append(x)
        tong_le += x

chan = tuple(chan)
le = tuple(le)

print("Tuple chẵn:", chan)
print("Tổng chẵn:", tong_chan)
print("Tuple lẻ:", le)
print("Tổng lẻ:", tong_le)