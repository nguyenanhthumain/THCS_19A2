def tim_so_fibonacci(n):
    """
    Sử dụng đệ quy để tìm số Fibonacci thứ n.

    Args:
        n (int): Vị trí của số Fibonacci cần tìm (n >= 0).

    Returns:
        int: Số Fibonacci tại vị trí thứ n.
    """
    if n < 0:
        raise ValueError("Vị trí n phải là số nguyên không âm.")
    if n == 0:
        return 0

    elif n == 1:
        return 1
    return tim_so_fibonacci(n - 1) + tim_so_fibonacci(n - 2)
f5 = tim_so_fibonacci(5)
print(f"Số Fibonacci thứ 5 là: {f5}")