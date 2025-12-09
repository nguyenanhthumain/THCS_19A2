import math
def la_so_nguyen_to(n):
  if n <= 1:
    return False
  for i in range(2, int(math.sqrt(n)) + 1):
    if n % i == 0:
      return False  
  return True 
def in_so_nguyen_to_trong_khoang(a, b):
  print(a, b)
  bat_dau = min(a, b)
  ket_thuc = max(a, b)
  so_nguyen_to_tim_thay = []
  for n in range(bat_dau, ket_thuc + 1):
    if la_so_nguyen_to(n):
      so_nguyen_to_tim_thay.append(n)
  if so_nguyen_to_tim_thay:
    print(so_nguyen_to_tim_thay)
  else:
    print("Không có số nguyên tố nào trong khoảng này.")
n1 = float(input("Nhập vào số n: "))
a1 = int(input("Nhập vào số a: "))
b1 = int(input("Nhập vào số b: "))
print(la_so_nguyen_to(n1))
print(in_so_nguyen_to_trong_khoang(a1,b1))