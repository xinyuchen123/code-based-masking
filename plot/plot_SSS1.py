import matplotlib.pyplot as plt
import numpy
import numpy as np
import calendar
from matplotlib.ticker import MultipleLocator

# 定义噪声级别 (Noise level)
noise_level_SSS_4_49 = np.arange(0.5,6,0.5)
noise_level_SSS_4_37 = numpy.arange(0.5,6.0,0.5)
noise_level_SSS_4_32= numpy.arange(0.5,6,0.5)
noise_level_BM_3_8= numpy.arange(0.5,6,0.5)


y=np.arange(6,18,1)


# 定义不同曲线的迹线数量 (Number of traces: log2(q))，这是伪造的数据，实际情况需根据实验数据填入
SSS_1_144_161_4_49= np.array([7.97, 9.64, 10.88, 11.84, 12.73, 13.49, 14.08,14.67,15.18,15.68,16.06])
SSS_1_51_54_4_37= np.array([8.02, 9.74, 10.99, 11.99, 12.81, 13.61, 14.29,14.83,15.36,15.79,16.19])
SSS_1_47_100_4_32= np.array([8.08, 9.81, 11.04, 12.04, 12.92, 13.71, 14.42,14.99,15.45,15.95,16.39])


# ipm_1_103_4_1 = np.array([10.23, 12.17, 13.61, 14.77, 15.64, 16.41,17])
BM_n_3 = np.array([11, 12, 12.8, 13.29, 13.85, 14.17, 14.72, 15.11, 15.37, 15.64, 16.03])


#_classic_test_patch,bmh,classic,fast,ggplot,grayscale,seaborn-v0_8这个风格不错


# ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background',
# 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind',
# 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted',
# 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk',
# 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
plt.figure(figsize=(6, 4))
# 绘制每一条曲线

plt.plot(noise_level_SSS_4_32, SSS_1_47_100_4_32, color='dodgerblue', marker=">", linestyle="-" ,label=r'weight_distroubtion, $\alpha=(1,47,100), d=4, B_d=32$',linewidth=0.6)
plt.plot(noise_level_SSS_4_37, SSS_1_51_54_4_37, color='deeppink', marker="*", linestyle="-" ,label=r'weight_distroubtion, $\alpha=(1,51,54), d=4, B_d=37$',linewidth=0.6)

plt.plot(noise_level_SSS_4_49, SSS_1_144_161_4_49,  color='darkorange', marker="^", linestyle="-" ,label=r'weight_distroubtion, $\alpha=(1,144,161), d=4, B_d=49$',linewidth=0.6)


plt.plot(noise_level_BM_3_8, BM_n_3 , color='black',  linestyle="--",marker="o",  label=r'BM, $n=3, d=3, B_d=8$',linewidth=1)
# plt.plot(noise_level, ipm_a_1_15_d3_bd1, 'b-^', label=r'IPM, $\alpha=(1,15), d=3, B_d=1$')
# plt.plot(noise_level, ipm_a_1_83_d3_bd6, 'orange-o', label=r'IPM, $\alpha=(1,83), d=3, B_d=6$')
# plt.plot(noise_level, ipm_a_1_115_d2_bd1, 'b-p', label=r'IPM, $\alpha=(1,115), d=2, B_d=1$')
# plt.plot(noise_level, ipm_a_1_2_d2_bd5, 'orange-^', label=r'IPM, $\alpha=(1,2), d=2, B_d=5$')
# plt.plot(noise_level, bm_n2_d2_bd8, 'k--p', label=r'BM, $n=2, d=2, B_d=8$')
plt.grid(True, linestyle='--', alpha=0.5)
# 设置图表标题和标签
plt.xlabel(r'Noise level: $\sigma^2$', fontsize=12)
plt.ylabel(r'Number of traces: log$_2(q)$', fontsize=12)
plt.xticks(noise_level_SSS_4_37)
plt.yticks(y)

# 设置刻度大小
# plt.xticks(fontsize=15)
# plt.yticks(fontsize=10)

# 添加图例
plt.legend(fontsize=8,loc='lower right')

# 设置网格
plt.grid(True)

# 显示图表
plt.show()
