def kiem_tra_so_armstrong(n):
    tong = 0          # biến lưu tổng các lũy thừa bậc 3 của các chữ số
    so_ban_dau = n          # lưu n vào temp để thao tác (không làm mất n gốc)
    
    while so_ban_dau > 0:
        chu_so = so_ban_dau % 10        # lấy chữ số cuối cùng của temp
        tong = tong + chu_so**3   # cộng lũy thừa bậc 3 của chữ số vào tong
        so_ban_dau = so_ban_dau // 10         # loại chữ số vừa lấy khỏi temp (chia lấy phần nguyên)
    
    if tong == n:
        return True
    else:
        return False
x=int(input("nhập số:"))
kqua=kiem_tra_so_armstrong(x)
print(kqua)