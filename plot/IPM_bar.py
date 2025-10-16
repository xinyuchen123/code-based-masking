import matplotlib.pyplot as plt
import numpy as np

# 数据
quantum_nodes = [1.0,1.5,2.0,2.5,3.0,3.5]

load_balanced = [ 0.4, 0.98, 2.1, 4.1,6.4,10] # 根据图中负载平衡的柱状图数据
max_flow = [ 0.46, 1.25,2.8,5.1,9.1,15]
widest_path = [ 0.46, 1.25,2.9,5.8,10.9,18]   # 根据图中宽度路径的柱状图数据
# x=np.arange(0,4.5,0.5)
y=np.arange(0,20,2)
# ipm_1_23_4_4= np.array([0.11, 0.4, 0.98, 2.1, 4.1, 6.4, 10,16])
# ipm_1_57_5_24= np.array([0.12, 0.46, 1.25, 2.9, 5.8, 10.9,18])
#
# ipm_1_103_4_1 = np.array([0.12, 0.46, 1.25, 2.8, 5.1, 9.1,15])
# BM_n_3 = np.array([0.21, 0.4, 0.66, 1.1, 1.45, 1.9, 2.65, 3.3, 4.25, 5.2, 6.7])
bar_width = 0.25  # 每个柱状的宽度
index = np.arange(len(quantum_nodes))  # X轴上的位置

# 创建柱状图

plt.bar(index , load_balanced, width=bar_width, color='green', label='IPM, H=(1 23),  $d=4, B_d=4$')
plt.bar(index +  bar_width, max_flow, width=bar_width, color='darkorange', label='IPM, H=(1 103),  $d=4, B_d=1$')
plt.bar(index+ 2 * bar_width, widest_path, width=bar_width, color='blue', label='IPM, H=(1 57), $d=5, B_d=24$')

# 添加标题和标签
plt.xlabel(r'Noise level: $\sigma^2$', fontsize=12)
plt.ylabel(r'Number of traces: 1e4', fontsize=12)
plt.xticks(index + bar_width, quantum_nodes)

# plt.xticks(x)
plt.legend(fontsize=12,loc='upper left')
plt.yticks(y)
# 显示图表
plt.show()