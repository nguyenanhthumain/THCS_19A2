def tim_tu_ngan_nhat(chuoi, n):
    ket_qua = []
    tu_hien_tai = ""
    chuoi = chuoi + " " 
    for ky_tu in chuoi:
        tu = ('A' <= ky_tu <= 'Z') or \
                ('a' <= ky_tu <= 'z') or \
                ('0' <= ky_tu <= '9')
        if tu:
            tu_hien_tai = tu_hien_tai + ky_tu
        else:
            if tu_hien_tai and len(tu_hien_tai) > n:
                ket_qua.append(tu_hien_tai)
            if tu_hien_tai:
                tu_hien_tai = ""
    return ket_qua
chuoi_nhap = input("Chuỗi: ")
n_nhap = int(input("N: "))
print(tim_tu_ngan_nhat(chuoi_nhap, n_nhap))