s = input("Nhập chuỗi: ")

ket_qua = ""
da_gap_space = False

for ch in s:
    if ch != ' ':
        ket_qua += ch
        da_gap_space = False
    else:
        if not da_gap_space:
            ket_qua += ' '
            da_gap_space = True

# xóa dấu cách cuối (nếu có)
if ket_qua != "" and ket_qua[-1] == ' ':
    ket_qua = ket_qua[:-1]

print("Chuỗi sau khi xử lý:")
print(ket_qua)
