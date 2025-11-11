Nam = int(input("Nhập năm: "))
Nam_nhuan = (Nam % 400 == 0) or (Nam % 4 == 0 and Nam % 100 != 0)
print(f"Năm {Nam} là năm nhuận: {Nam_nhuan}")
