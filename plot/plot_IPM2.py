import matplotlib.pyplot as plt
import numpy
import numpy as np
import calendar
from matplotlib.ticker import MultipleLocator

# 定义噪声级别 (Noise level)
noise_level_IPM_5_24 = numpy.arange(0.5,4.0,0.5)
noise_level_IPM_4_4 = np.arange(0.5,4.5,0.5)
noise_level_IPM_4_1 = numpy.arange(0.5,4.0,0.5)
noise_level_BM_n_3= numpy.arange(0.5,6,0.5)

y=np.arange(0,21,2)


# 定义不同曲线的迹线数量 (Number of traces: log2(q))，这是伪造的数据，实际情况需根据实验数据填入
ipm_1_23_4_4= np.array([0.11, 0.4, 0.98, 2.1, 4.1, 6.4, 10,16])
ipm_1_57_5_24= np.array([0.12, 0.46, 1.25, 2.9, 5.8, 10.9,18])

ipm_1_103_4_1 = np.array([0.12, 0.46, 1.25, 2.8, 5.1, 9.1,15])
BM_n_3 = np.array([0.21, 0.4, 0.66, 1.1, 1.45, 1.9, 2.65, 3.3, 4.25, 5.2, 6.7])
# python first_order_IPM.py 1 2 57 3.5 170000 1000
#_classic_test_patch,bmh,classic,fast,ggplot,grayscale,seaborn-v0_8这个风格不错
# plt.style.use('classic')

# ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background',
# 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind',
# 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted',
# 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk',
# 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
plt.figure(figsize=(6, 4))
# 绘制每一条曲线
plt.plot(noise_level_IPM_5_24, ipm_1_57_5_24, color='blue', marker="v", linestyle="-" ,label=r'IPM, H=(1,57), d=5, B_d=24',linewidth=1.0)
plt.plot(noise_level_IPM_4_1, ipm_1_103_4_1, color='deeppink', marker="d", linestyle="-" ,label=r'IPM, H=(1,103), d=4, B_d=1',linewidth=1.0)
plt.plot(noise_level_IPM_4_4, ipm_1_23_4_4,  color='darkorange', marker="^", linestyle="-" ,label=r'IPM, H=(1,23), d=4, B_d=4',linewidth=1.0)

# 在图形内部绘制虚线网格
plt.grid(True, linestyle='--', alpha=0.5)
plt.plot(noise_level_BM_n_3, BM_n_3 ,color='black',  linestyle="--",marker="o",   label=r'BM, $n=3, d=3, B_d=8$',linewidth=1.5)
# plt.plot(noise_level, ipm_a_1_15_d3_bd1, 'b-^', label=r'IPM, $\alpha=(1,15), d=3, B_d=1$')
# plt.plot(noise_level, ipm_a_1_83_d3_bd6, 'orange-o', label=r'IPM, $\alpha=(1,83), d=3, B_d=6$')
# plt.plot(noise_level, ipm_a_1_115_d2_bd1, 'b-p', label=r'IPM, $\alpha=(1,115), d=2, B_d=1$')
# plt.plot(noise_level, ipm_a_1_2_d2_bd5, 'orange-^', label=r'IPM, $\alpha=(1,2), d=2, B_d=5$')
# plt.plot(noise_level, bm_n2_d2_bd8, 'k--p', label=r'BM, $n=2, d=2, B_d=8$')

# 设置图表标题和标签
plt.xlabel(r'Noise level: $\sigma^2$', fontsize=12)
plt.ylabel(r'Number of traces: 1e4', fontsize=12)
plt.xticks(noise_level_BM_n_3)
plt.yticks(y)

# 设置刻度大小
# plt.xticks(fontsize=15)
# plt.yticks(fontsize=10)

# 添加图例
plt.legend(fontsize=8,loc='upper left')

# 设置网格
plt.grid(True)

# 显示图表
plt.show()
