import sys
import os
duong_dan = os.path.abspath("../thu_vien_chung")
sys.path.append(duong_dan)
import xu_li_so
so = 7
if xu_li_so.kiem_tra_so_nguyen_to(so):
    print(so, "là số nguyên tố")
else:
    print(so, "không phải là số nguyên tố")