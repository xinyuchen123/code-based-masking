import time


def get01(b):
     while b > 0:
    # 获取当前最低位的值（0或1）
       bit = b & 1
       print(bit, end='')  # 输出当前位，不换行
    # 将b向右移动一位，准备检查下一位
       b >>= 1
# 输出：10000011

start_time = time.time()

def multiply_GF256(a, b):


    irreducible_polynomial = 0x1a3


    result = 0

    while b:
        # 如果b的最低位为1，则加到结果中
        if b & 1:
            result ^= a

        # 检查a的最高位
        high_bit_set = a & 0x80
        a <<= 1
        if high_bit_set:
            a ^= irreducible_polynomial

        b >>= 1

    return result & 0xFF  # 确保结果在8位内

# 示例：计算两个元素的乘积
a = 0x57  # 示例元素
b = 0x83  # 示例元素
result = multiply_GF256(a, b)
print(f"GF(256)中 {a} 和 {b} 的乘积是: {result}")
end_time = time.time()
print(f"程序运行时间: {end_time - start_time}秒")

get01(131)
