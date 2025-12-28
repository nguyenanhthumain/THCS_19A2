import csv

# Đảm bảo đường dẫn đúng đến thư mục bai6
file_path = "bai6/nhan_vien.csv" 

try:
    with open(file_path, 'r', encoding='utf-8') as csvfile:
        # 1. Đọc file CSV
        reader = csv.DictReader(csvfile)
        
        print(f"{'ID':<5} | {'Họ và Tên':<20} | {'Mức Lương'}")
        print("-" * 45)
        
        found = False
        for row in reader:
            # 2. "Dọn dẹp" khoảng trắng cho cả tên cột (key) và dữ liệu (value)
            # Bước này giúp tránh lỗi KeyError nếu file CSV có dấu cách thừa
            clean_row = {k.strip(): v.strip() for k, v in row.items()}
            
            # 3. Lấy dữ liệu và kiểm tra điều kiện lương > 50000
            try:
                # Kiểm tra xem các cột ID, Tên, Lương có tồn tại không
                id_val = clean_row['ID']
                ten_val = clean_row['Tên']
                luong_val = int(clean_row['Lương'])
                
                if luong_val > 50000:
                    print(f"{id_val:<5} | {ten_val:<20} | {luong_val}")
                    found = True
                    
            except KeyError as e:
                print(f"Lỗi: File CSV thiếu cột {e}. Hãy kiểm tra lại tiêu đề dòng 1.")
                break # Thoát vòng lặp nếu sai tiêu đề
                
        if not found:
            print("Không có nhân viên nào có lương > 50000")

except FileNotFoundError:
    print(f"Không tìm thấy file tại: {file_path}")
except Exception as e:
    print(f"Có lỗi hệ thống xảy ra: {e}")