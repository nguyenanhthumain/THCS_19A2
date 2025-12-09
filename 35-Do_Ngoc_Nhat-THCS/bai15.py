import math
def la_so_nguyen_to(n):
  if n <= 1:
    return False
  limit = int(math.sqrt(n)) + 1
  for i in range(2, limit):
    if n % i == 0:
      return False 
  return True 
n1 = int(input("Nhập số nguyên dương n: "))
print(la_so_nguyen_to(n1))
def in_so_nguyen_to_trong_khoang():
  a = 100
  b = 500
  print(f"Các số nguyên tố trong khoảng [{a}, {b}] là:")
  so_nguyen_to_tim_thay = []
  for n in range(a, b + 1):
    if la_so_nguyen_to(n):
      so_nguyen_to_tim_thay.append(n)
  if so_nguyen_to_tim_thay:
    print(so_nguyen_to_tim_thay)
in_so_nguyen_to_trong_khoang()