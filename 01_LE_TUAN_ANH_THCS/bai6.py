# bài 6
nam = input("nhập năm:")
nam = int(nam)
if (nam % 400 == 0) or ((nam % 4 == 0) and (nam % 100 != 0)):
    print("năm nhuận")
else:
    print("không phải năm nhuận")

