def tim_so_fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return tim_so_fibonacci(n - 1) + tim_so_fibonacci(n - 2)
n = int(input("Nhập n: "))

if n < 0:
    print("n phải là số nguyên không âm!")
else:
    print(f"Số Fibonacci thứ {n} là:", tim_so_fibonacci(n))