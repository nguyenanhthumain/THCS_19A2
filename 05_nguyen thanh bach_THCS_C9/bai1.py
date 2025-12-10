def chuyen_doi_nhiet_do(do_c):
    do_f = (do_c*1.8) + 32
    return do_f 
do_c = float(input("nhiet do c:"))
print("hiet do f la",chuyen_doi_nhiet_do(do_c))

