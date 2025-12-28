
ds_so = [10, 25, 7, 14, 31, 42]
with open("so_nguyen.txt", "w", encoding="utf-8") as f:
    for so in ds_so:
        f.write(str(so) + "\n")
print("Đã ghi danh sách số nguyên vào file so_nguyen.txt")
