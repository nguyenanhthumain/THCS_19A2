
with open("san_pham.txt", "rb") as nguon, open("copy_san_pham.txt", "wb") as dich:
    while True:
        khoi = nguon.read(1024)
        if not khoi:
            break
        dich.write(khoi)

print("Đã sao chép file sang copy_san_pham.txt")
