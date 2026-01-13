def chuyen_doi_nhiet_do(do_c):
    do_F=(do_c *1.8)+32
    return(do_F)
độ_C=float(input("nhập độ C:"))
kết_quả=chuyen_doi_nhiet_do(độ_C)
print(f"độ F là: {kết_quả :.2f}")

