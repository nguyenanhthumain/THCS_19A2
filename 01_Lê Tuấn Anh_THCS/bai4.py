with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.write("ID,Ten san pham,Gia\n")
    f.write("1,Laptop,1200\n")
    f.write("2,Chuot may tinh,25\n")
    f.write("3,Ban phim,75\n")

id_can_sua = input("Nhập ID sản phẩm cần cập nhật: ")
gia_moi = input("Nhập giá mới: ")

ds_moi = []

with open("san_pham.txt", "r", encoding="utf-8") as f:
    for dong in f:
        dong = dong.strip()
        if dong.startswith(id_can_sua + ","):
            phan = dong.split(",")
            dong = f"{phan[0]},{phan[1]},{gia_moi}"
        ds_moi.append(dong)

with open("san_pham.txt", "w", encoding="utf-8") as f:
    for dong in ds_moi:
        f.write(dong + "\n")