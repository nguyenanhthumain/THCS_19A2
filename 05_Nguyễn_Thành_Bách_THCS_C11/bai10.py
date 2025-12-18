matrix = [[1, 2], [3, 4], [5, 0]]
max_sum = -float('inf')
max_row_idx = 0
for i in range(len(matrix)):
    current_sum = 0
    for val in matrix[i]:
        current_sum += val
    if current_sum > max_sum:
        max_sum = current_sum
        max_row_idx = i
print(f"Hàng {max_row_idx} có tổng lớn nhất là {max_sum}")