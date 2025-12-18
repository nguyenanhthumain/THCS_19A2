a = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))
tu = ""
ket_qua = []
for i in a:
    if i != ' ':
        tu += i
    else:
        if len(tu) > n:
            ket_qua.append(tu)
        tu = ""
# kiểm tra từ cuối
if len(tu) > n:
    ket_qua.append(tu)

print("Các từ có độ dài > n:")
for t in ket_qua:
    print(t)