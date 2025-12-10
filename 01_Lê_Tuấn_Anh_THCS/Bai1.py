#Bài1
def chuyen_doi_nhiet_do(do_c):
    do_F = do_c * 9/5 + 32 # công thức đổi dộ C sang F
    return do_F
c = float(input("nhập nhiệt độ C:"))
f = chuyen_doi_nhiet_do(c)
print("nhiệt độ tương ứng theo F là:", f)
