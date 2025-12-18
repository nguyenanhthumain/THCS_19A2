kwh = int(input("Nhập số kwh điện tiêu thụ: "))

if kwh <= 100:
    tien = kwh * 1678
elif kwh <= 200:
    tien = 100 * 1678 + (kwh - 100)