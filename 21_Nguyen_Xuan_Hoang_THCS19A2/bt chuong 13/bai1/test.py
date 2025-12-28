# Mở tập tin bạn đã tạo thủ công
# Lưu ý: file Python và file bai_tap.txt nên nằm chung một thư mục
try:
    with open("bai_tap.txt", "r", encoding="utf-8") as file:
        # 1. Sử dụng read() để đọc toàn bộ nội dung
        content = file.read()
        
        # 2. Tách các từ dựa trên khoảng trắng
        words = content.split()
        
        # 3. Đếm và in kết quả
        total_words = len(words)
        
        print("--- Nội dung đọc được ---")
        print(content)
        print("-------------------------")
        print(f"Tổng số từ trong tập tin là: {total_words}")

except FileNotFoundError:
    print("Không tìm thấy file 'bai_tap.txt'. Hãy chắc chắn rằng bạn đã để nó cùng thư mục với file code này.")