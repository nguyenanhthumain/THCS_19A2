def tinh_tong_chan_le(danh_sach):
    tong_chan = 0
    tong_le = 0
    for so in danh_sach:
        if so % 2 == 0:
            tong_chan = tong_chan + so
        else:
            tong_le = tong_le + so
    return tong_chan, tong_le
danh_sach_so = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
tong_chan, tong_le = tinh_tong_chan_le(danh_sach_so)
print(f"Danh sách: {danh_sach_so}")
print(f"Tổng các số chẵn: {tong_chan}")
print(f"Tổng các số lẻ: {tong_le}")