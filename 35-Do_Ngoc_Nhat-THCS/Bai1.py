def dem_ky_tu_ngan(chuoi):
    chu_cai, chu_so, dac_biet = 0, 0, 0
    for ky_tu in chuoi:
        if ky_tu.isalpha():
            chu_cai += 1
        elif ky_tu.isdigit():
            chu_so += 1
        else:
            dac_biet += 1
    print(f"Chữ cái: {chu_cai}, Chữ số: {chu_so}, Đặc biệt: {dac_biet}")
chuoi_nhap = input("Nhập chuỗi: ")
dem_ky_tu_ngan(chuoi_nhap)