def bai13():
    print("Kiểm tra ma trận đơn vị")
    dong = int(input("Nhập số dòng: "))
    cot = int(input("Nhập số cột: "))
    
    if dong != cot:
        print("Không phải ma trận vuông → Không thể là ma trận đơn vị")
        return
    
    ma_tran = []
    print("Nhập ma trận:")
    for i in range(dong):
        hang = []
        for j in range(cot):
            so = int(input(f"  Phần tử [{i}][{j}]: "))
            hang.append(so)
        ma_tran.append(hang)
    
    la_don_vi = True
    for i in range(dong):
        for j in range(cot):
            if i == j:  
                if ma_tran[i][j] != 1:
                    la_don_vi = False
                    break
            else:  
                if ma_tran[i][j] != 0:
                    la_don_vi = False
                    break
        if not la_don_vi:
            break
    
    if la_don_vi:
        print("Ma trận này là ma trận đơn vị")
    else:
        print("Ma trận này KHÔNG phải là ma trận đơn vị")

if __name__ == "__main__":
    bai13()