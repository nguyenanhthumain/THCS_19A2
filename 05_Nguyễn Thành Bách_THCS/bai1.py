n = int(input("Nhập số n: "))

if n < 0:
    print("Không phải số chính phương")
else:
    i = 0
    while i * 2 <= n:
        if i * i == n:
            print("Là số chính phương")
            break
        i += 1
    else:
        print("Không phải số chính phương")