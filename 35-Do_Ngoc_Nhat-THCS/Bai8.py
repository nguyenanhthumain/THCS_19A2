# Nhập cân nặng và chiều cao
can_nang = float(input("Nhập cân nặng(kg): "))
chieu_cao = float(input("Nhập chiều cao(mét): "))
# Tính chỉ số BMI
bmi = can_nang / (chieu_cao * chieu_cao)
# In kết quả làm tròn 2 chữ sô thập phân
print(f"Chỉ số BMI của bạn là: {bmi:.2f}")