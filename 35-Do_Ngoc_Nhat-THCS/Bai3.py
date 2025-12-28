danh_sach_so = [1, 5, 8, 15, 24, 36]
with open("so_nguyen.txt", "w", encoding="utf-8") as file:
    for so in danh_sach_so:
        file.write(str(so) + "\n")
