import csv

def count_rows_with_consecutive_ones(file_path):
    count = 0  # 包含至少连续15个'1'的行数
    total_rows = 0  # 总行数

    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            total_rows += 1  # 更新总行数
            # 将行中的每个元素连接成一个字符串，中间用逗号分隔
            row_str = ''.join(row).replace(';', '')  # 去掉逗号

            for char in row_str:
                # 如果当前字符是'1'，增加连续'1'的计数
                if char == '1':
                    consecutive_ones += 1
                    # 如果连续'1'的计数达到15，增加总行数并跳出内层循环
                    if consecutive_ones == 10:
                        count += 1
                        break  # 停止对该行的进一步检索
                else:
                    # 如果当前字符不是'1'，重置连续'1'的计数
                    consecutive_ones = 0

    total_rows-=4
    # 计算满足条件的行数占总行数的百分比
    percentage = (count / total_rows) * 100 if total_rows > 0 else 0
    return count, percentage

# 替换 'your_file.csv' 为你的CSV文件路径
file_path = '4_49_5.5_69000_1000_with_1_144_161.csv'
result_count, result_percentage = count_rows_with_consecutive_ones(file_path)
print(file_path)
print(f"Total rows with at least 10 consecutive 1's: {result_count}")
print(f"Percentage of rows with at least 10 consecutive 1's: {result_percentage:.2f}%")
