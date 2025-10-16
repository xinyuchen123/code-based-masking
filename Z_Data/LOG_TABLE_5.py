def generate_field_elements(generator, field_size):
    elements = [0] * field_size
    elements[0] = 1  # 设置元素0为1
    x = generator
    for i in range(1, field_size):
        elements[i] = x
        x = (x * generator) % field_size
    return elements

# 选择生成元2和有限域大小256
generator = 2
field_size = 256

# 生成有限域GF(256)的元素
field_elements = generate_field_elements(generator, field_size)
print(field_elements)

