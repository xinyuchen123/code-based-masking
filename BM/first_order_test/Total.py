import csv


def count_rows_with_consecutive_ones(file_path):
    count = 0

    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            row_str = ''.join(row).replace(';', '')  # 去掉逗号
            if '1' * 10 in row_str:  # 检查是否有连续15个1
                count += 1
                continue;

    return count


# 替换 'your_file.csv' 为你的CSV文件路径
file_path = 'second_order_boolean.csv_sigma=0.6_trace=2500_corner_cut=10.csv'
result = count_rows_with_consecutive_ones(file_path)
print(f"Total rows with at least 15 consecutive 1's: {result}")