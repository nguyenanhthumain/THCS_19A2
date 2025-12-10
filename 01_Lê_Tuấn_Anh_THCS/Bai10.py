def tim_so_fibonacci(n):
    if n == 1 or n == 2:
        return 1
    else:
        return tim_so_fibonacci(n - 1) + tim_so_fibonacci(n - 2) # công thức fibonacci

n = int(input("Nhập n: "))
print("Số Fibonacci thứ", n, "là:", tim_so_fibonacci(n))