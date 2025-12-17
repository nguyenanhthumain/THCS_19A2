def dich_chuyen_phai(danh_sach, k):
    n = len(danh_sach) 
    if n == 0:
        return []
    so = k % n
    if so == 0:
        return danh_sach
    danh_sach_moi = [0] * n 
    for i in range(n):
        vi_tri_moi = (i + so) % n
        danh_sach_moi[vi_tri_moi] = danh_sach[i]   
    return danh_sach_moi
chuoi_dau_vao = input("Nhập danh sách: ")
k_nhap = int(input("Nhập số vị trí dịch chuyển sang phải: "))    
danh_sach_string = []
phan_tu = ""
for ky_tu in chuoi_dau_vao:
    if ky_tu.isdigit() or (ky_tu == '-' and phan_tu == ""): # Hỗ trợ số âm
        phan_tu = phan_tu + ky_tu
    elif ky_tu == ' ' or ky_tu == ',':
        if phan_tu != "":
            danh_sach_string.append(phan_tu)
            phan_tu = ""
if phan_tu != "":
    danh_sach_string.append(phan_tu)
danh_sach_goc = []
for so_str in danh_sach_string:
    danh_sach_goc.append(int(so_str))
    danh_sach_dich = dich_chuyen_phai(danh_sach_goc, k_nhap)
    print(f"Danh sách gốc: {danh_sach_goc}")
    print(f"Số lần dịch chuyển (k): {k_nhap}")
    print(f"Danh sách sau khi dịch chuyển: {danh_sach_dich}")

