def tim_ucln(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a
def toi_gian_phan_so(tu, mau):
    if mau == 0:
        print("Lỗi: Mẫu số không thể bằng 0")
        return
    ucln = tim_ucln(tu, mau)
    tu_moi = tu // ucln
    mau_moi = mau // ucln
    if mau_moi < 0:
        tu_moi = -tu_moi
        mau_moi = -mau_moi
    print(f"Phân số tối giản: {tu_moi}/{mau_moi}")
print("phân số tối giản ")
tu = int(input("Nhập tử số: "))
mau = int(input("Nhập mẫu số: "))
toi_gian_phan_so(tu, mau)