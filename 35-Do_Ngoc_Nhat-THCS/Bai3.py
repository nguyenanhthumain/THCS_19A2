def xoa_khoang_trang_thua(chuoi):
    ket_qua = ""
    co_khoang_trang_truoc = False
    for ky_tu in chuoi:
        if ky_tu == " ":
            if not co_khoang_trang_truoc:
                ket_qua = ket_qua + " "
            co_khoang_trang_truoc = True
        else:
            ket_qua = ket_qua + ky_tu
            co_khoang_trang_truoc = False
    do_dai = len(ket_qua) 
    vi_tri_cuoi = do_dai - 1
    while vi_tri_cuoi >= 0 and ket_qua[vi_tri_cuoi] == " ":
        vi_tri_cuoi = vi_tri_cuoi - 1
    chuoi_da_xu_ly = ""
    i = 0
    while i <= vi_tri_cuoi:
        chuoi_da_xu_ly = chuoi_da_xu_ly + ket_qua[i]
        i = i + 1
    return chuoi_da_xu_ly
chuoi_nhap = input("Nhập chuỗi cần xử lý: ")
chuoi_sau_xu_ly = xoa_khoang_trang_thua(chuoi_nhap)
print("\nChuỗi sau khi xóa khoảng trắng thừa:")
print(f"'{chuoi_sau_xu_ly}'")