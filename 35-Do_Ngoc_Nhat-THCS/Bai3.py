def kiem_tra_so_armstrong(n):
  chuoi_so = str(n)
  tong_luy_thua_3 = 0
  for chu_so_str in chuoi_so:
    chu_so = int(chu_so_str)
    tong_luy_thua_3 += chu_so ** 3
  return tong_luy_thua_3 == n
print(kiem_tra_so_armstrong(153))