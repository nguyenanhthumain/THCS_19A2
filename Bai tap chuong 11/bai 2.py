s = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))

tu = ""
print("Các từ có độ dài lớn hơn", n, "là:")

for i in s:
    if i != ' ':
        tu += i
    else:
        if len(tu) > n:
            print(tu)
        tu = ""

# kiểm tra từ cuối cùng (vì chuỗi có thể không kết thúc bằng dấu cách)
if len(tu) > n:
    print(tu)
