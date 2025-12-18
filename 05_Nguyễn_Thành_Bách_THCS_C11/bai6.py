lst = [1, 2, 3, 4, 5, 6]
tổng_chẵn = tổng_lẻ = 0
for x in lst:
    if x % 2 == 0: tổng_chẵn += x
    else: tổng_lẻ += x
print(f"Tổng chẵn: {tổng_chẵn}, Tổng lẻ: {tổng_lẻ}")