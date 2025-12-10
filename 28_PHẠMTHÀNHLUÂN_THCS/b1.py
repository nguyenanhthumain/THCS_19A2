def chuyen_doi_nhiet_do(do_c) :
    return do_c*1.8+32
do_c = float(input("Nhập độ C : "))
do_f = chuyen_doi_nhiet_do(do_c)
print(f"{do_c} độ C = {do_f} độ F")



