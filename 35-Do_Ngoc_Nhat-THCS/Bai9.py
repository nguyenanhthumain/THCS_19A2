# Nhập số kWh điện đã tiêu thụ
kWh_dien = float(input("Nhập số kWh đã tiêu thụ: "))
# Định nghĩa các hằng số
Gia1, Gia2, Gia3 = 1678, 1734, 2014
Bac1, Bac2, Bac3 = 100, 200, 300
# Tính bằng toán tử và phép nhân boolean
tong_tien = 0
# Bậc 1
tien_tron_b1 = Bac1 * Gia1 * (kWh_dien > Bac1)
tien_le_b1 = kWh_dien * Gia1 * (kWh_dien <= Bac1)
tong_tien += tien_tron_b1 + tien_le_b1
# Bậc 2
tien_tron_b2 = (Bac2 - Bac1) * Gia2 * (kWh_dien > Bac2)
tien_le_b2 = (kWh_dien - Bac1) * Gia2 * (kWh_dien > Bac1) * (kWh_dien <= Bac2)
tong_tien += tien_tron_b2 + tien_le_b2
# Bậc 3
tien_tron_b3 = (Bac3 - Bac2) * Gia3 * (kWh_dien > Bac3)
tien_le_b3 = (kWh_dien - Bac2) * Gia3 * (kWh_dien > Bac2) * (kWh_dien <= Bac3)
tong_tien += tien_tron_b3 + tien_le_b3
# Nếu số kWh > bậc 3
tien_vuot_300 = (kWh_dien - Bac3) * Gia3 * (kWh_dien > Bac3)
tong_tien += tien_vuot_300
# In kết quả ra
print(f"Số kWh tiêu thụ: {kWh_dien:,.2f} kWh")
print(f"Tổng số tiền điện phải trả: {tong_tien:,.0f} VNĐ")