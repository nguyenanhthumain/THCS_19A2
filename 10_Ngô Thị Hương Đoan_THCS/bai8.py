can_nang = float(input("Nhập cân nặng(kg): "))
chieu_cao = float(input("Nhập chiều câo(m): "))
bmi = can_nang / (chieu_cao ** 2)
print("chỉ số BMI là:",round(bmi, 2))