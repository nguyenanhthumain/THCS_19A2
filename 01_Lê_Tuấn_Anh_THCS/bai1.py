# nhập module math để dùng hàm sqrt (căn bậc hai)
import math
i = int(input("nhập i:"))
if int(math.sqrt(i)) ** 2 == i:
    print(i, "là số chính phương") # VD: 9 là số chính phương vìa căn bậc hai cảu 9 là 3, 3 là số tự nhiên
else:
    print(i, "không phải số chính phương") # VD: 10 không phải là số chính phương vì căn bậc hai của 10 không phải là 1 số tự nhiên