import csv

with open("nhan_vien.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Ten", "Luong"])
    writer.writerow([1, "An", 60000])
    writer.writerow([2, "Binh", 45000])
    writer.writerow([3, "Chi", 70000])


with open("nhan_vien.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("Nhân viên có lương > 50000:")
    for dong in reader:
        if int(dong["Luong"]) > 50000:
            print(dong)