import csv
with open("nhan_vien.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Ten", "Luong"])
    writer.writerow([1, "Hieu", 55000])
    writer.writerow([2, "Lan", 48000])
    writer.writerow([3, "Tuan", 72000])
print("Nhân viên có lương trên 50000:")
with open("nhan_vien.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["Luong"]) > 50000:
            print(row)
