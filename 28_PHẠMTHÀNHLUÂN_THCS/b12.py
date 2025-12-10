so_chan = lambda x : x%2 == 0
def so_chan(x) :
    if x %2 ==0 : 
        return True 
    else : 
        return False
x = float(input("Nhập x : "))
lasochan = so_chan(x)
print(lasochan)
