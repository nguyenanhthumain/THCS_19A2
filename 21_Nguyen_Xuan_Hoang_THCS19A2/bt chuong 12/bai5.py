import sys
import os

duong_dan_hien_tai = os.path.dirname(__file__) 
duong_dan_cha = os.path.dirname(duong_dan_hien_tai)
duong_dan_thu_vien = os.path.join(duong_dan_cha, "thu_vien_chung")
sys.path.append(os.path.abspath(duong_dan_thu_vien))

import xu_ly_so

so_test = 13
if xu_ly_so.kiem_tra_so_nguyen_to(so_test):
    print(f"Kết quả: {so_test} là số nguyên tố")
else:
    print(f"Kết quả: {so_test} không phải số nguyên tố")