s = input("nhap chuoi :")
chu_cai = 0
chu_so= 0
ki_tu = 0
for i in s :
    if i.isalpha():
        chu_so +=1
    elif i.isdigit():
        chu_so +=1
    else:
        ki_tu += 1
print(chu_cai)   
print(chu_so)   
print(ki_tu) 