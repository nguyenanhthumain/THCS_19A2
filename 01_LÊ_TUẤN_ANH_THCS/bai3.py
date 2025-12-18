a = input("Nhập chuỗi: ")

ket_qua = ""
trang_truoc = False

for i in a:
    if i != ' ':
        ket_qua += i
        trang_truoc = False
    else:
        if not trang_truoc:
            ket_qua += ' '
            trang_truoc = True

print("Chuỗi sau khi xử lý:")
print(ket_qua)