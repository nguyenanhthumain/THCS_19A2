def bai_15():
    def la_so_nguyen_to(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    print("\nBài 15: Số nguyên tố")
    
    n = 17  
    if la_so_nguyen_to(n):
        print(f"{n} là số nguyên tố")
    else:
        print(f"{n} không phải số nguyên tố")
    
    print("\nCác số nguyên tố từ 100 đến 500:")
    dem = 0
    for num in range(100, 501):
        if la_so_nguyen_to(num):
            print(num, end=" ")
            dem += 1
            if dem % 10 == 0: 
                print()
    
    print(f"tổng cộng: {dem} số nguyên tố")


    
   
