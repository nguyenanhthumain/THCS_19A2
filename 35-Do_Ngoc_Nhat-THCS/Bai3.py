# Nhập tử số và mẫu số từ người dùng
tu_so_goc = int(input("Nhập tử số: "))
mau_so_goc = int(input("Nhập mẫu số: "))
# Xử lý các trường hợp đặc biệt với if/else 
if mau_so_goc == 0:
    print(" Mẫu số không thể bằng 0.")
else:
    if tu_so_goc == 0:
        print("Phân số đã tối giản là: 0")
    else:
        # Tìm ƯCLN
        a = abs(tu_so_goc)
        b = abs(mau_so_goc)
        # Xác định số nhỏ hơn để giới hạn vòng lặp tìm ƯCLN
        if a > b:
            so_nho_hon = b
        else:
            so_nho_hon = a
        ucln = 1
        # Vòng lặp tìm ƯCLN
        for i in range(1, so_nho_hon + 1):
            if (a % i == 0) and (b % i == 0):
                ucln = i  
        # --- Tối giản phân số bằng cách chia cho ƯCLN ---
        tu_so_moi = tu_so_goc // ucln
        mau_so_moi = mau_so_goc // ucln
        # Đảm bảo mẫu số luôn dương theo quy ước toán học
        if mau_so_moi < 0:
            tu_so_moi = -tu_so_moi
            mau_so_moi = -mau_so_moi           
        print(f"Phân số đã tối giản là: {tu_so_moi}/{mau_so_moi}")
