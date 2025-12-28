from chuoi_utility import dao_nguoc_chuoi, dem_so_tu
chuoi = "Nguyễn Thị Thanh Thảo"
chuoi_dao = dao_nguoc_chuoi(chuoi)
so_tu = dem_so_tu(chuoi)
print("Chuỗi ban đầu:", chuoi)
print("Chuỗi đảo ngược:", chuoi_dao)
print("Số từ trong chuỗi:", so_tu)