sodien = int(input("so dien: "))
if sodien <= 100:
    sodien = sodien *  1.678
    print("so tien dien = ", sodien)
elif sodien > 100 and sodien <= 200:
    sodien = sodien * 1.734
    print("so tien dien = ", sodien)
elif sodien > 200 and sodien < 300:
    sodien = sodien * 2.014
    print("so tien dien = ", sodien)