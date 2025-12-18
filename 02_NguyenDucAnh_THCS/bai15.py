n = int(input("Nhập số phần tử của tuple: "))

temp = []
i = 0
while i < n:
    x = int(input("Nhập phần tử thứ " + str(i) + ": "))
    temp.append(x)
    i += 1

t = tuple(temp)

chan = []
le = []
tong_chan = 0
tong_le = 0

i = 0
while i < len(t):
    if t[i] % 2 == 0:
        chan.append(t[i])
        tong_chan = tong_chan + t[i]
    else:
        le.append(t[i])
        tong_le = tong_le + t[i]
    i += 1

tuple_chan = tuple(chan)
tuple_le = tuple
print("Tuple ban đầu:", t)
print("Tuple các số chẵn:", tuple_chan)
print("Tổng các số chẵn:", tong_chan)
print("Tuple các số lẻ:", tuple_le)
print("Tổng các số lẻ:", tong_le)
