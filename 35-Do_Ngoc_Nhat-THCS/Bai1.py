def chuyen_doi_nhiet_do(do_c):
  # Công thức chuyển đổi từ C sang F: F = (C * 9/5) + 32
  do_f = (do_c * 1.8) + 32
  return do_f
Do_c = float(input("Nhập độ C: "))
Do_f = chuyen_doi_nhiet_do(Do_c)
print(Do_f)





