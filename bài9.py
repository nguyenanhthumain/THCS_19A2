def tinh_tong_chu_so(n):
    if n < 10:  
        return n
    else:
        chu_so_cuoi = n % 10 
        phan_con_lai = n // 10  
        return chu_so_cuoi + tinh_tong_chu_so(phan_con_lai)
print(" tổng chữ số (đệ quy)")
print(f"tổng chữ số của 12345: {tinh_tong_chu_so(12345)}")