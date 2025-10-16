# 初始化表
table = [0] * 256
table[0] = 1  # g^0

# 生成元为 x + 1，模多项式为 x^8 + x^4 + x^3 + x + 1 (0x11B)
modulus = 0x11B

# 生成幂次表
for i in range(1, 255):
    # m_table[i] = m_table[i-1] * (x + 1) 的简写形式
    # 在Python中，左移相当于乘以2（x的幂次增加），异或相当于加上x（因为x的最低位是1）
    table[i] = (table[i - 1] << 1) ^ table[i - 1]

    # 如果最高位（第8位）被设置，则模上 m(x)
    if table[i] & 0x100:
        table[i] ^= modulus

arc_table=[0]*256

for i in range(0,254):
        arc_table[table[i]] = i;

print(table)
print(arc_table)
#     # 打印结果（可选）
# for i in range(256):  # 只打印前16个元素作为示例
#     print(f"table[{i:2d}] = {table[i]:02X}")
# for i in range(256):  # 只打印前16个元素作为示例
#     print(f"table[{i:2d}] = {arc_table[i]:02X}")




