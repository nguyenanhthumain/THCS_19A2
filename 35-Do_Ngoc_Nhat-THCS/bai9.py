def tinh_tong_chu_so(n):
  if n < 10:
    return n
  else:
    return (n % 10) + tinh_tong_chu_so(n // 10)
n1 = int(input("Nhập số nguyên n: "))
print(tinh_tong_chu_so(n1))