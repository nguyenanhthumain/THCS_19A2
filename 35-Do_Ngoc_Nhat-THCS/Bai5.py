def kiem_tra_so_doi_xung(n):
  so_goc = n
  so_dao_nguoc = 0
  a = n
  while a > 0:
    chu_so_cuoi = a % 10
    so_dao_nguoc = so_dao_nguoc * 10 + chu_so_cuoi
    a //= 10
  return so_dao_nguoc == so_goc
n1 = float(input("Nhập vào 1 số n: "))
print(kiem_tra_so_doi_xung(n1))