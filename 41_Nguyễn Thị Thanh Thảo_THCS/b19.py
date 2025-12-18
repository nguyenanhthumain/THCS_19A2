sinh_vien = {
    'Thao': 8,
    'Hoan': 9,
    'Xuan': 8,
    'Nguyen': 9
}

nhom_theo_diem = {}

for ten in sinh_vien:
    diem = sinh_vien[ten]

    if diem in nhom_theo_diem:
        nhom_theo_diem[diem].append(ten)
    else:
        nhom_theo_diem[diem] = [ten]

print(nhom_theo_diem)
