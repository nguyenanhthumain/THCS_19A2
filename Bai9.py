# Nhập số kWh tiêu thụ
kwh = int(input("Nhập số kWh đã tiêu thụ: "))

# Tính tiền theo bậc thang
if kwh <= 100:
    tien = kwh * 1678

elif kwh <= 200:
    tien = 100 * 1678 + (kwh - 100) * 1734

elif kwh <= 300:
    tien = 100 * 1678 + 100 * 1734 + (kwh - 200) * 2014

else:
    # Nếu bài chỉ yêu cầu đến bậc 3, ta tính hết phần vượt 300 kWh theo bậc 3
    tien = 100 * 1678 + 100 * 1734 + 100 * 2014
    tien += (kwh - 300) * 2014

# In kết quả
print("Tổng tiền điện phải trả là:", tien, "VNĐ")
