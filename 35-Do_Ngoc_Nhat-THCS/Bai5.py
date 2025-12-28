# Tên tập tin nguồn và tập tin đích
file_nguon = "nguon.dat"
file_dich = "ban_sao.dat"
# Mở tập tin nguồn và đích ở chế độ nhị phân
with open(file_nguon, "rb") as f_nguon:
    with open(file_dich, "wb") as f_dich:
        while True:
            du_lieu = f_nguon.read(1024)
            # Nếu không còn dữ liệu thì dừng
            if not du_lieu:
                break
            # Ghi dữ liệu vào tập tin đích
            f_dich.write(du_lieu)
print("Sao chép tập tin thành công!")
