def giai_phuong_trinh_bac_nhat(a, b):
  # 1. Trường hợp a = 0
  if a == 0:
    # Phương trình trở thành 0*x + b = 0
    if b == 0:
      print("Phương trình có VÔ SỐ NGHIỆM.")
    else: # b != 0
      print("Phương trình VÔ NGHIỆM.")
  # 2. Trường hợp a != 0
  else:
    # Phương trình có nghiệm duy nhất: x = -b/a
    nghiem = -b / a
    print(nghiem)
x1= float(input("Nhập số x: "))
y1= float(input("Nhập số y: "))
tong_nghiem =giai_phuong_trinh_bac_nhat(x1,y1)
print(tong_nghiem)