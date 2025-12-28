# chuoi_utility.py

def dao_nguoc_chuoi(chuoi):
    """Hàm đảo ngược chuỗi."""
    return chuoi[::-1]

def dem_so_tu(chuoi):
    """Hàm đếm số từ bằng cách tách chuỗi dựa trên khoảng trắng."""
    danh_sach_tu = chuoi.split()
    return len(danh_sach_tu)