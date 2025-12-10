la_so_chan = lambda n: n % 2 == 0
n = int(input("Nhập một số nguyên: "))
ket_qua = la_so_chan(n)
print(f"Số {n} có phải là số chẵn không? {ket_qua}")