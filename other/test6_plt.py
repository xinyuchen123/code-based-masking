import matplotlib.pyplot as plt
import numpy as np
import os

# # code = create_generalized_bicycle_codes(36, [0, 9, 28, 31], [0, 1, 21, 34])  # [[72,8,10]]
# BP_x = [0.0009, 0.0108, 0.0647619, 0.1073, 0.1931, 0.33]
# BP_z = [0.0003, 0.0075, 0.0365, 0.1037, 0.2062, 0.3273]
# BPOSD_x = [0.0001, 0.002, 0.0127, 0.0357, 0.0818, 0.1494]
# BPOSD_z = [0.0002, 0.0018, 0.0104, 0.0361, 0.0787, 0.1553]
# NBP_x = [9.25925926e-05, 1.14814815e-03, 3.94907407e-03, 8.69907407e-03, 1.53888889e-02, 2.21527778e-02]
# NBP_z = [0.00016667, 0.00124074, 0.00370833, 0.0082963,  0.01475, 0.02129167]

# # code = create_generalized_bicycle_codes(127, [0, 15, 20, 28, 66], [0, 58, 59, 100, 121])  # [[254,28,14<=d<=20]]
# BP_x = [0.0001, 0.0012, 0.0074, 0.0419, 0.1665, 0.3955]
# BP_z = [0.0002, 0.0008, 0.0067, 0.0398, 0.167, 0.3924]
# BPOSD_x = [6.25925926e-05, 0.0005, 0.0041, 0.0357, 0.1202, 0.2892]
# BPOSD_z = [8.25925926e-05, 0.0007, 0.006, 0.0272, 0.1101, 0.2897]
# NBP_x = [1.70603675e-05, 1.66666667e-04, 1.15091864e-03, 8.64435696e-03, 2.13923885e-02, 3.60708661e-02]
# NBP_z = [8.70603675e-06, 0.00018879, 0.00204724, 0.00779134, 0.02113911, 0.0353622]

# # code, A_list, B_list = create_bivariate_bicycle_codes(15, 3, [9], [1, 2], [2, 7], [0])  # 90
# BP_x = [0.0001, 0.0015, 0.009, 0.0401, 0.0866, 0.1717]
# BP_z = [0.0003, 0.002, 0.0125, 0.0316, 0.0898, 0.1721]
# BPOSD_x = [0.0001, 0.0009, 0.0065, 0.0189, 0.0511, 0.0987]
# BPOSD_z = [0.0001, 0.0011, 0.0074, 0.0203, 0.0486, 0.0923]
# NBP_x = [1.48148148e-05, 3.07407407e-04, 1.29629630e-03, 3.98888889e-03, 6.77777778e-03, 1.17296296e-02]
# NBP_z = [5.55555556e-05, 3.37037037e-04, 1.54074074e-03, 3.65925926e-03, 6.82962963e-03, 1.11629630e-02]

# code, A_list, B_list = create_bivariate_bicycle_codes(12, 6, [3], [1, 2], [1, 2], [3])  # 144
BP_x1 = [0.00965278, 0.01625, 0.0223611, 0.02729167, 0.02993056, 0.03444444]
BP_z1 = [0.01416667, 0.02222222, 0.02819444, 0.02861111, 0.03361111, 0.03666667]
BP_x = [0.0033, 0.0087, 0.0181, 0.03729167, 0.0774, 0.1365]
BP_z = [0.00241, 0.0055, 0.0115, 0.02861111, 0.0624, 0.1375]
BPOSD_x = [0.0001, 0.0008, 0.003, 0.0102, 0.0298, 0.0823]
BPOSD_z = [7.48148148e-05, 0.0003, 0.0029, 0.0097, 0.0352, 0.0829]
NBP_x = [1.55555556e-05, 0.00015046, 0.00071991, 0.00227083, 0.00591898, 0.01006481]
NBP_z = [5.55555556e-05, 0.00023611, 0.00086343, 0.00295602, 0.0068287, 0.01181944]

# NBP
result_1_1 = [(x + y) / 2 for x, y in zip(BP_x, BP_z)]
result_1_2 = [(x + y) / 2 for x, y in zip(BPOSD_x, BPOSD_z)]
result_1_3 = [(x + y) / 2 for x, y in zip(NBP_x, NBP_z)]
result_1_4 = [(x + y) / 2 for x, y in zip(BP_x1, BP_z1)]
# result_1_1.reverse()
# result_1_2.reverse()
# result_1_3.reverse()

# x_values_given = [0.004, 0.0075, 0.017, 0.030, 0.053, 0.095]
x_values_given = [0.01, 0.02, 0.03, 0.04, 0.05, 0.06]
# x_values_given.reverse()
# 生成从10^-1到10^-6的坐标点
y_values_logscale = np.logspace(-1, -6, num=100)
x_values_logscale = np.logspace(-1, -3, num=100)
# 创建一个新的绘图
plt.figure(figsize=(6, 5.5))
# plt.figure(figsize=(8, 7))
# 设置纵坐标为对数刻度
plt.yscale('log')
# plt.xscale('log')

# 在对数刻度下绘制给定的纵坐标值并连线
# plt.semilogy(x_values_given, result_1_4, marker='o', linestyle='-', color='green', label='BP')
plt.semilogy(x_values_given, result_1_1, marker='o', linestyle='-', color='green', label='BP')
plt.semilogy(x_values_given, result_1_2, marker='*', linestyle='-', color='blue', label='BP_OSD')
plt.semilogy(x_values_given, result_1_3, marker='D', linestyle='-', color='orange', label='NBP')

# 设置标签字体大小为12点
plt.legend(fontsize=6)

# 在每个数据点上绘制横坐标和纵坐标的虚线
for x_val in zip(x_values_given):
    plt.axvline(x_val, color='gray', linestyle='--', linewidth=0.5)  # 横坐标虚线

# 设置边框线宽相同
plt.gca().spines['bottom'].set_linewidth(1.2)  # X轴
plt.gca().spines['top'].set_linewidth(1.2)  # 顶部边框
plt.gca().spines['left'].set_linewidth(1.2)  # Y轴
plt.gca().spines['right'].set_linewidth(1.2)  # 右侧边框

# 设置刻度线朝向内部，加长加粗
plt.tick_params(direction='in', length=8, width=1)

# 在图形内部绘制虚线网格
plt.grid(True, linestyle='--', alpha=0.5)

# 添加标题和标签
# plt.title('PC-CSS code(N=49)')
plt.xlabel('physics error rate')
plt.ylabel('logical error rate')

# 定义保存路径和文件名
save_path = './image-1'  # 替换成你想要保存的文件夹路径
file_name = '6-2-1-1.eps'  # 图像文件名

# 显示图例,必须在保存图像之前
plt.legend()

# 确保文件夹存在，如果不存在则创建
os.makedirs(save_path, exist_ok=True)

# 保存图像到指定路径
plt.savefig(os.path.join(save_path, file_name))

# 显示图形
plt.show()
