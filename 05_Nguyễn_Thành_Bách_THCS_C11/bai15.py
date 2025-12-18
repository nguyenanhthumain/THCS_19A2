tup = (1, 2, 3, 4, 5, 6)
chan = ()
le = ()
tong_chan = tong_le = 0
for x in tup:
    if x % 2 == 0:
        chan += (x,)
        tong_chan += x
    else:
        le += (x,)
        tong_le += x
print(f"Chẵn: {chan}, Tổng: {tong_chan}")
print(f"Lẻ: {le}, Tổng: {tong_le}")