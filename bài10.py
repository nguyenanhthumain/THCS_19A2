def tim_so_fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return tim_so_fibonacci(n-1) + tim_so_fibonacci(n-2)
print("dãy Fibonacci")
print(f"Số Fibonacci thứ 6: {tim_so_fibonacci(6)}")  