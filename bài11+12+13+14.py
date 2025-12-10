print("\nBài 11-14: Hàm Lambda")

# bài 11
tich_ba_so = lambda a, b, c: a * b * c
print(f"Tích của 2, 3, 4: {tich_ba_so(2, 3, 4)}")

# bài 12
kiem_tra_so_chan = lambda n: n % 2 == 0
print(f"4 có chẵn? {kiem_tra_so_chan(4)}")

# bài 13
kiem_tra_so_duong = lambda n: n > 0
print(f"-3 có dương? {kiem_tra_so_duong(-3)}")

# bài 14
tong_hai_so = lambda a, b: a + b
print(f"Tổng 5 + 7: {tong_hai_so(5, 7)}")