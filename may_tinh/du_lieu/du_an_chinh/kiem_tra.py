import sys
import os

thu_muc_cha = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
duong_dan_thu_vien = os.path.join(thu_muc_cha, "thu_vien_chung")

sys.path.append(duong_dan_thu_vien)

import xu_ly_so

ac_so_kiem_tra = [2, 3, 4, 5, 17, 20, 29, 31, 50]
for so in cac_so_kiem_tra:
    ket_qua = xu_ly_so.kiem_tra_so_nguyen_to(so)
    loai_so = "là số nguyên tố" if ket_qua else "không phải số nguyên tố"
    print(f"Số {so}: {loai_so}")