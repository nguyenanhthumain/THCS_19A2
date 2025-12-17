def gia_tri_thu_hai(a):
    max1 = a[0]
    max2 = a[0]
    i = 0
    while i < len(a):
        gia_tri = a[i]
        if gia_tri > max1:
            max2 = max1
            max1 = gia_tri
        elif gia_tri > max2 and gia_tri < max1:
            max2 = gia_tri        
        i = i + 1
    if max1 == max2:
        return None 
    return max2
danh_sach_so = [1,8,16,36,5]
ket_qua = gia_tri_thu_hai(danh_sach_so)
print(f"Danh sách: {danh_sach_so}")
print(f"Giá trị lớn thứ hai: {ket_qua}")
