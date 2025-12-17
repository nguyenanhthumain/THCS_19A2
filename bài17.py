def bai17():
    print("Tìm key có giá trị lớn nhất")
    n = int(input("Nhập số cặp key-value: "))
    
    if n <= 0:
        print("Số cặp phải > 0!")
        return
    
    keys = []
    values = []
    
    for i in range(n):
        key = input(f"Nhập key thứ {i+1}: ")
        value = int(input(f"Nhập value cho '{key}': "))
        keys.append(key)
        values.append(value)
    
    max_value = values[0]
    max_index = 0
    
    for i in range(1, n):
        if values[i] > max_value:
            max_value = values[i]
            max_index = i
    
    print(f"\nKey có giá trị lớn nhất: '{keys[max_index]}' = {max_value}")

if __name__ == "__main__":
    bai17()