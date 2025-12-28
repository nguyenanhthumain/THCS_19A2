def kiem_tra_so_nguyen_to(so):
    if so <= 1:
        return False
    if so <= 3:
        return True
    if so % 2 == 0 or so % 3 == 0:
        return False
    
    i = 5
    while i * i <= so:
        if so % i == 0 or so % (i + 2) == 0:
            return False
        i += 6
    return True