def tim_cap_so_tong_K(danh_sach, K):
    ket_qua = []
    n = len(danh_sach) 
    for i in range(n):
        for j in range(i + 1, n):
            if danh_sach[i] + danh_sach[j] == K:
                ket_qua.append((danh_sach[i], danh_sach[j]))
    return ket_qua
d = [3, 5, 2, 8, 11, 7, 15, 4, 6]
K_tong = 10
cap_tim_thay = tim_cap_so_tong_K(d, K_tong)
print(f"Danh sách: {d}")
print(f"Tổng cần tìm (K): {K_tong}")
print(f"Các cặp tìm thấy: {cap_tim_thay}")