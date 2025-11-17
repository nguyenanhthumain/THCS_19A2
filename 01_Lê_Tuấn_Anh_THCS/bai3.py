tu = int(input("nhập tử số:"))
mau = int(input("nhập mẫu số:"))
if mau == 0:
    print("phân số không hợp lệ")
else: 
    i = 2 # bắt đầu chia từ 2
    while i <= min(abs(tu), abs(mau)): # abs là trị tuyệt đối, phải dùng abs vì nếu là giá trị âm sẽ không thể duyệt được ước
        if tu % i == 0 and mau % i == 0:
            tu //= i # thực hiện phép chia làm tròn cận dưới và gán kq cho toán hạng đầu
            mau //= i # thực hiện phép chia làm tròn cận dưới và gán kq cho toán hạng đầu
        else:
            i += 1 # tăng dần cho tới khi không chia được nữa
    print("phân số tói giản:", tu, "/", mau)  
#VD:12 và 18
#   B1: xem có chia hết cho 2 không
#12 chia hết cho 2
#18 chia hết cho 2
#→ CHIA → được 6/9
#   B2: có chia hết cho 2 nữa không
#6 chia hết
#9 không → bỏ qua
#   B3: xem có chia hết cho 3 không
#6 chia hết
#9 chia hết
#→ CHIA → được 2/3
#   B4: xem có chia hết cho 3 nữa không
#2 không chia hết
#→ DỪNG
#ketqua: 2/3