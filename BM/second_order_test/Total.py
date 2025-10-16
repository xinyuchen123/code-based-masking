import csv


def all_rows(file_path):
    rows=0
    with open(file_path, 'r') as csvfile:

         reader = csv.reader(csvfile)

         for row in reader:

            rows += 1
            continue;


    rows = rows - 3
    return row


def count_rows_with_consecutive_ones(file_path):
    count = 0

    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            row_str = ''.join(row).replace(';', '')  # 去掉逗号
            if '1' * 15 in row_str:  # 检查是否有连续15个1
                count += 1
                continue;


    return count


# 替换 'your_file.csv' 为你的CSV文件路径
file_path = '../../data/second_order_boolean.csv_sigma=0.5_trace=2200.csv'

row=all_rows(file_path)
result = count_rows_with_consecutive_ones(file_path)
p=(result/row)*100
print(f"Total rows with at least 15 consecutive 1's: {result}")
print(f"本次实验成功率是: {p}")