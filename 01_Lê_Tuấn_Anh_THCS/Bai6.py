def la_so_nguyen_to(n):
    """
    ta thấy với các số chắn hẫu như đều không phải số nguyên tố, ngoại trừ 2. vì vậy bỏ qua bộ số chẵn và chỉ kiểm tra số lẻ, 2 xử lí riêng.
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    i = 3
    while i*i <= n: #nếu i > căn n thì i*i > n
        if n % i == 0:
            return False   # nếu tìm được ước chia hết thì n không phải là số nguên tố
        i += 2
    return True   #không tìm được ước nào thì n là số nguyên tố

def in_so_nguyen_to_trong_khoang(a, b):
    for i in range(a, b):  #duyệt từ a đến b
        if la_so_nguyen_to(i):
            print(i, end=" ")  # in số ngto ra trên cùng 1 dòng

a = int(input("nhập a:"))
b = int(input("nhập b:"))
print("các số ngto trong khoảng:")
in_so_nguyen_to_trong_khoang(a, b)