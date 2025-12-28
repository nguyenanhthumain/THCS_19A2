
noi_dung = """Python là một ngôn ngữ lập trình mạnh mẽ, dễ học và có nhiều ứng dụng.
Nó được sử dụng rộng rãi trong phát triển web, khoa học dữ liệu, trí tuệ nhân tạo và tự động hóa.
Cộng đồng Python rất lớn và hỗ trợ tuyệt vời, với nhiều thư viện phong phú để giải quyết mọi vấn đề."""
with open("vanban.txt", "w", encoding="utf-8") as f:
    f.write(noi_dung)
with open("vanban.txt", "r", encoding="utf-8") as f:
    text = f.read()
print("Nội dung file:\n", text)
tong_tu = len(text.split())
print("Tổng số từ trong file:", tong_tu)
