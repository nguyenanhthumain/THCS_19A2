n = int(input("Nhập n: "))

for num in range(2, n):
    test = True

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            test = False
            break

    if test:
        print(num)
