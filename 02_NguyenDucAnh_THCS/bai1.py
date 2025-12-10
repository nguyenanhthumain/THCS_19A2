def chuyen_doi_nhiet_do (do_c):
    do_f = do_c * 9/5 + 32
    return do_f
nhiet_do_c = float(input("Nhập nhiệt độ C:"))
nhiet_do_f =  chuyen_doi_nhiet_do(nhiet_do_c)
print("Nhiệt độ F là :",nhiet_do_f)