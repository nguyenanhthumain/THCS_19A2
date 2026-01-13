n = int(input("Nhập số nguyên dương n: "))
def tim_so_fibonacci(n):
    if (n==1 or n==2):
        return 1
    else: 
        return tim_so_fibonacci(n-1) + tim_so_fibonacci(n-2)
print(tim_so_fibonacci(n))