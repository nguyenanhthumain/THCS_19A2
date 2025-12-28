import os

# Đường dẫn đến file văn bản trong thư mục bài tập của bạn
file_path = "bai1/bai_tap.txt" 

try:
    with open(file_path, "r", encoding="utf-8") as file:
        # 1. Đọc nội dung
        content = file.read()
        
        # Chuyển về chữ thường và tách từ để việc đếm chính xác hơn
        # (Ví dụ: 'Python' và 'python' sẽ được tính là 1 từ)
        words = content.lower().split()
        
        # 2. Tạo một từ điển để lưu tần suất
        word_count = {}
        
        # 3. Duyệt qua các từ và cập nhật từ điển
        for word in words:
            # Loại bỏ các dấu câu cơ bản dính vào từ để đếm chuẩn hơn
            word = word.strip(".,!?:;\"")
            
            if word: # Kiểm tra nếu từ không bị rỗng sau khi xóa dấu
                if word in word_count:
                    word_count[word] += 1
                else:
                    word_count[word] = 1
        
        # 4. In kết quả theo định dạng bảng dễ đọc
        print(f"{'Từ':<20} | {'Số lần xuất hiện'}")
        print("-" * 35)
        
        # Sắp xếp từ điển theo số lần xuất hiện giảm dần (tùy chọn)
        sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
        
        for word, count in sorted_words:
            print(f"{word:<20} | {count}")

except FileNotFoundError:
    print(f"Lỗi: Không tìm thấy file '{file_path}'.")
    print(f"Thư mục hiện tại của bạn là: {os.getcwd()}")