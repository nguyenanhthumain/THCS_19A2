# bài 5
# công thức tính lãi đơn là: lãi = gốc * lãi suất * thời gian(năm)
# nhập số tiền gốc
tien_gui = input("nhập số tiền gửi ban đầu:")
tien_gui = float(tien_gui)
# nhập số tiền lãi theo %
lai_suat_nam = input("nhập lãi suất hàng năm:")
lai_suat_nam = float(lai_suat_nam)
# chuyển lãi xuất % sang phần thập phân
lai_suat = lai_suat_nam / 100
# tính toán
lai_1_thang = tien_gui * lai_suat * (1/12)
lai_2_quy = tien_gui * lai_suat * (6/12)
lai_3_nam = tien_gui * lai_suat * 3
print("tiền lãi sau 1 tháng:", lai_1_thang)
print("tiền lãi sau 2 tháng:", lai_2_quy)
print("tiền lãi sau 3 năm:", lai_3_nam)