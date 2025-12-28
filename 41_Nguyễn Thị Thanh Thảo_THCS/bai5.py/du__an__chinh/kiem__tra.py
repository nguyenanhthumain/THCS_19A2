import sys
sys.path.append("thu__vien__chung")  

from thu__vien__chung.xu__ly__so import kiem_tra_nguyen_to

so = int(input("Nhập một số cần kiểm tra: "))

if kiem_tra_nguyen_to(so):
    print(so, "là số nguyên tố")
else:
    print(so, "không phải số nguyên tố")