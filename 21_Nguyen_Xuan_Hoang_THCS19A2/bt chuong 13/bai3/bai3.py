# 1. Tạo danh sách các số nguyên
numbers = [10, 25, 30, 45, 50, 65, 80, 95]

# 2. Đường dẫn đến file bạn đã tạo thủ công
# Nếu bạn chạy code từ thư mục gốc 'TIN HOC CO SO', đường dẫn sẽ là:
file_path = "bai3/so_nguyen.txt"

try:
    # 3. Mở file với chế độ "w" để ghi dữ liệu
    with open(file_path, "w", encoding="utf-8") as file:
        
        # Duyệt qua từng số trong danh sách
        for n in numbers:
            # 4. Ghi số và thêm ký tự xuống dòng \n
            # Phải dùng str(n) vì hàm write chỉ nhận kiểu chuỗi
            file.write(str(n) + "\n")
            
    print(f"Đã ghi thành công {len(numbers)} số vào file '{file_path}'!")

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file hoặc thư mục 'bai3'. Hãy kiểm tra lại tên thư mục!")