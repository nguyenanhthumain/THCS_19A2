def bai11():
    print("Kiểm tra ma trận đối xứng")
    n = int(input("Nhập kích thước ma trận (n x n): "))
    
    ma_tran = []
    print("Nhập ma trận:")
    for i in range(n):
        hang = []
        for j in range(n):
            so = int(input(f"  Phần tử [{i}][{j}]: "))
            hang.append(so)
        ma_tran.append(hang)
    
    la_doi_xung = True
    for i in range(n):
        for j in range(n):
            if ma_tran[i][j] != ma_tran[j][i]:
                la_doi_xung = False
                break
        if not la_doi_xung:
            break
    
    if la_doi_xung:
        print("Ma trận này là ma trận đối xứng")
    else:
        print("Ma trận này KHÔNG phải là ma trận đối xứng")

if __name__ == "__main__":
    bai11()