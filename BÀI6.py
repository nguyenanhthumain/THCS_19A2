a = (int(input("Nhập năm : ")))
nam_nhuan = (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0)
print("Năm nhuận : ", nam_nhuan)