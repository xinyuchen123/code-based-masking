import matplotlib.pyplot as plt
import numpy as np

# 数据
quantum_nodes = [1.5,2.5,3.5,4.5,5.5]

load_balanced = [ 0.19, 0.68, 1.75, 3.7,7] # 根据图中负载平衡的柱状图数据
max_flow = [ 0.205, 0.72,2.0,4.2,7.5]
widest_path = [ 0.21, 0.77,2.2,4.5,8.6]
BM_3 = [ 0.66, 1.45,2.65,4.25,6.6] # 根据图中宽度路径的柱状图数据
# x=np.arange(0,4.5,0.5)
y=np.arange(0,9,1)
# SSS_1_144_161_4_49= np.array([0.19, 0.68, 1.75,3.7,,7])
# SSS_1_51_54_4_37= np.array([ 0.205,  0.72,  2.0,4.2,7.5])
# SSS_1_47_100_4_32= np.array([0.21, 0.77,  2.2,4.5,8.6])
#

# BM_n_3 = np.array([0.66,  1.45,  2.65,  4.25,  6.6])
# ipm_1_23_4_4= np.array([0.11, 0.4, 0.98, 2.1, 4.1, 6.4, 10,16])
# ipm_1_57_5_24= np.array([0.12, 0.46, 1.25, 2.9, 5.8, 10.9,18])
#
# ipm_1_103_4_1 = np.array([0.12, 0.46, 1.25, 2.8, 5.1, 9.1,15])
# BM_n_3 = np.array([0.21, 0.4, 0.66, 1.1, 1.45, 1.9, 2.65, 3.3, 4.25, 5.2, 6.7])
bar_width = 0.2 # 每个柱状的宽度
index = np.arange(len(quantum_nodes))  # X轴上的位置

# 创建柱状图

plt.bar(index , load_balanced, width=bar_width, color='green', label='SSS, H=(1 144 161),  $d=4, B_d=49$')
plt.bar(index +  bar_width, max_flow, width=bar_width, color='darkorange', label='SSS, H=(1 51 54),  $d=4, B_d=37$')
plt.bar(index+ 2 * bar_width, widest_path, width=bar_width, color='blue', label='SSS, H=(1 47 100), $d=4, B_d=32$')
# plt.bar(index+ 3 * bar_width, BM_3, width=bar_width, color='red', label='BM , d=3, B_d=8')

# 添加标题和标签
plt.xlabel(r'Noise level: $\sigma^2$', fontsize=12)
plt.ylabel(r'Number of traces: 1e4', fontsize=12)
plt.xticks(index + bar_width, quantum_nodes)

# plt.xticks(x)
plt.legend(fontsize=12,loc='upper left')
plt.yticks(y)
plt.savefig("SSS2.pdf", format='pdf', dpi=300)
# 显示图表
plt.show()