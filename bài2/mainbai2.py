from chuoi_utility import dao_nguoc_chuoi

chuoi = "Xin chao cac ban sinh vien nam nhat"
ket_qua = dao_nguoc_chuoi(chuoi)
print("Chuỗi gốc:", chuoi)
print("Chuỗi đảo ngược:", ket_qua)