def loai_bo_trung_lap_giu_thu_tu(danh_sach):
    ket_qua = []
    da_xuat_hien = []
    for phan_tu in danh_sach:
        co_trung_lap = False
        i = 0
        while i < len(da_xuat_hien):
            if phan_tu == da_xuat_hien[i]:
                co_trung_lap = True
                break
            i = i + 1
        if not co_trung_lap:
            ket_qua.append(phan_tu)
            da_xuat_hien.append(phan_tu)    
    return ket_qua

danh_sach_goc = [8, 'Q', 31, 5, 19, 'L', 24, 'Q', 19]
ket_qua = loai_bo_trung_lap_giu_thu_tu(danh_sach_goc)
print(f"Danh sách gốc: {danh_sach_goc}")
print(f"Danh sách sau khi loại bỏ trùng lặp: {ket_qua}")
