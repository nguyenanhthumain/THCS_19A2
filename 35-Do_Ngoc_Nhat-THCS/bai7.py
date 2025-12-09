def tinh_tong_so_hoan_hao_trong_khoang(a, b):
  tong_hoan_hao = 0
  for n in range(a, b + 1):
    if n > 1:
      tong_uoc_so = 1  
      limit = int(n**0.5)
      for i in range(2, limit + 1):
        if n % i == 0:
          tong_uoc_so += i        
          uoc_doi = n // i
          if uoc_doi != i:
            tong_uoc_so += uoc_doi 
      if tong_uoc_so == n:
        tong_hoan_hao += n
  return tong_hoan_hao
a1 = int(input("Nhập vào số a: "))
b1 = int(input("Nhập vào số b: "))
print(tinh_tong_so_hoan_hao_trong_khoang(a1,b1))