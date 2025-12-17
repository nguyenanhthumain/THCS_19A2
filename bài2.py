print("Tìm từ dài hơn n")
chuoi = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))

tu_hien_tai = ""
ket_qua = []

chuoi += " "

for ky_tu in chuoi:
    if ky_tu != " ":
        tu_hien_tai += ky_tu
    else:
        if len(tu_hien_tai) > n:
            ket_qua.append(tu_hien_tai)
        tu_hien_tai = ""

print(f"Các từ dài hơn {n}: {ket_qua}")