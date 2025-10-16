class GF256Element:
    def __init__(self, value):
        self.value = value % 256

    def __add__(self, other):
        return GF256Element((self.value + other.value) % 256)

    def __mul__(self, other):
        result = 0
        for i in range(8):
            if (other.value >> i) & 1:
                result ^= self.value << i
        return GF256Element(result)

    def __str__(self):
        return hex(self.value)


# 不可约多项式的系数
irreducible_polynomial = [1, 0, 0, 1, 1, 0, 1, 1]

# 生成GF(256)的元素
gf256_elements = [GF256Element(i) for i in range(256)]

# 测试加法和乘法
a = gf256_elements[222]
b = gf256_elements[5]
print("a + b =", a + b)
print("a * b =", a * b)

