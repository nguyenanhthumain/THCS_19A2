def kiem_tra_so_nguyen_to(n):
    if n <= 1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
def in_so_nguyen_to_100_500():
    dem = 0
    
    for n in range(100, 501): 
        if kiem_tra_so_nguyen_to(n):
            print(n, end=" ")
            dem += 1
            
    if dem == 0:
        print("Không có số nguyên tố nào trong khoảng này.")

n = int(input("Nhập một số nguyên dương: "))
if kiem_tra_so_nguyen_to(n):
    print(str(n) + " là một số nguyên tố")
else:
    print(str(n) + " không là số nguyên tố")