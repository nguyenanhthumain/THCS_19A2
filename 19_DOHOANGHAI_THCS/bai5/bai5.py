# Giả sử chúng ta sẽ sao chép file 'san_pham.txt' từ bài trước thành 'san_pham_copy.txt'
source_file = "bai1/san_pham.txt"  # Tập tin nguồn
destination_file = "bai1/san_pham_copy.txt"  # Tập tin đích

try:
    # 4. Sử dụng câu lệnh 'with' để đảm bảo cả hai tập tin được đóng an toàn
    # 1. Mở tập tin nguồn ở chế độ đọc nhị phân ('rb')
    # 2. Mở tập tin đích ở chế độ ghi nhị phân ('wb')
    with open(source_file, "rb") as f_src, open(destination_file, "wb") as f_dest:
        
        print(f"Đang sao chép từ {source_file} sang {destination_file}...")
        
        # 3. Đọc từng khối dữ liệu (1024 byte mỗi lần) và ghi vào tập tin đích
        buffer_size = 1024 
        while True:
            chunk = f_src.read(buffer_size) # Đọc một khối dữ liệu
            if not chunk:
                break # Nếu không còn dữ liệu (đọc xong) thì thoát vòng lặp
            
            f_dest.write(chunk) # Ghi khối dữ liệu vừa đọc vào file đích

    print("Sao chép tập tin hoàn tất thành công!")

except FileNotFoundError:
    print(f"Lỗi: Không tìm thấy tập tin nguồn '{source_file}'.")
except Exception as e:
    print(f"Có lỗi xảy ra: {e}")