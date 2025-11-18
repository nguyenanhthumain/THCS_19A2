# Nhập vào 1 số 
so_nhap = int(input("Nhập vào 1 số: "))
# VIết điều kiện để biết đâu là số chính phương
if so_nhap < 0 :
    print("Số nhập không phải là số chính phương vì nó âm ")
else :
    can_bac_hai = so_nhap ** 0.5
    if can_bac_hai == int(can_bac_hai) :
        print("Số nhập là số chính phương")
    else :
        print("Số nhập không phải là số chính phương")