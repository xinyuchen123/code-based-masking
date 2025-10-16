import matplotlib.pyplot as plt
import numpy
import numpy as np
import calendar
from matplotlib.ticker import MultipleLocator

# 定义噪声级别 (Noise level)
noise_level_SSS_3_9 = np.arange(0.5,5.5,0.5)
noise_level_SSS_2_1 = numpy.arange(0.5,5.5,0.5)
noise_level_SSS_2_10= numpy.arange(0.5,5.5,0.5)
noise_level_BM_3_8= numpy.arange(0.5,5.5,0.5)

noise_level_BM_n_2= numpy.arange(0.5,5.5,0.5)
y=np.arange(6,17,1)


# 定义不同曲线的迹线数量 (Number of traces: log2(q))，这是伪造的数据，实际情况需根据实验数据填入
SSS_0x1dd_3_9= np.array([7.97, 9.45, 10.45, 11.34, 11.89,12.43, 12.97, 13.43,13.87,14.25])
SSS_0x139_2_1= np.array([7.32, 8.97, 9.78, 10.45, 10.89, 11.45, 11.81,12.20,12.55,12.83])
SSS_0x11b_2_10= np.array([6.32, 7.53, 8.32, 8.64, 8.97, 9.34, 9.64,9.94,10.23,10.64])

BM_n_2 = np.array([7.41, 8.08, 8.81, 9.15, 9.55, 9.81, 10.17,10.45,10.64,10.81])
# ipm_1_103_4_1 = np.array([10.23, 12.17, 13.61, 14.77, 15.64, 16.41,17])
BM_n_3 = np.array([11, 12, 12.8, 13.29, 13.85, 14.17, 14.72, 15.11, 15.37, 15.64])


#_classic_test_patch,bmh,classic,fast,ggplot,grayscale,seaborn-v0_8这个风格不错


# ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background',
# 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind',
# 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted',
# 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk',
# 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
plt.figure(figsize=(6, 4))
# 绘制每一条曲线

plt.plot(noise_level_SSS_3_9, SSS_0x1dd_3_9, color='dodgerblue', marker="s", linestyle="-" ,label=r'SSS, H=(1 141 232),g(x)=0x1dd' ,linewidth=1.0)
plt.plot(noise_level_SSS_2_1, SSS_0x139_2_1, color='deeppink', marker="s", linestyle="-" ,label=r'SSS, H=(1 141 232),g(x)=0x139',linewidth=1.0)

plt.plot(noise_level_SSS_2_10, SSS_0x11b_2_10,  color='darkorange', marker="s", linestyle="-" ,label=r'SSS, H=(1 141 232),g(x)=0x11b',linewidth=1.0)

plt.plot(noise_level_BM_n_2, BM_n_2 ,color='black',  linestyle="--",marker="x",   label=r'BM, $n=2, d=2, B_d=8$',linewidth=1)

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
plt.xticks(noise_level_SSS_2_1)
plt.yticks(y)

# 设置刻度大小
# plt.xticks(fontsize=15)
# plt.yticks(fontsize=10)

# 添加图例
plt.legend(fontsize=7,loc='lower right')

# 设置网格
plt.grid(True)
plt.savefig("SSS1.pdf", format='pdf', dpi=300)
# 显示图表
plt.show()
