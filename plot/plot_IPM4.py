import matplotlib.pyplot as plt
import numpy
import numpy as np
import calendar
from matplotlib.ticker import MultipleLocator

# 定义噪声级别 (Noise level)
noise_level_IPM_3_1 = np.arange(0.5,5.0,0.5)
noise_level_IPM_2_1 = numpy.arange(0.5,5.0,0.5)
noise_level_IPM_5_24 = numpy.arange(0.5,4.0,0.5)
noise_level_SSS_3_9 = np.arange(0.5,5.5,0.5)
noise_level_SSS_2_1 = numpy.arange(0.5,5.5,0.5)
noise_level_SSS_2_10= numpy.arange(0.5,5.5,0.5)
noise_level_BM_n_3= numpy.arange(0.5,5.0,0.5)
noise_level_BM_n_2= numpy.arange(0.5,4.0,0.5)
x=np.arange(0,5.0,0.5)
y=np.arange(9,19,1)


# 定义不同曲线的迹线数量 (Number of traces: log2(q))，这是伪造的数据，实际情况需根据实验数据填入
ipm_0x1a3_3_1= np.array([9.97, 11.60, 12.83, 13.67, 14.43, 15, 15.55,16,16.46])
ipm_0x18b_2_1 = np.array([9.23, 10.23, 10.89, 11.5, 11.9, 12.29,12.62,12.95,13.45])
ipm_0x139_5_24 = np.array([10.23, 12.17, 13.61, 14.82, 15.82, 16.73,17.46])

SSS_0x1dd_3_9= np.array([7.97, 9.45, 10.45, 11.34, 11.89,12.43, 12.97, 13.43,13.87,14.25])
SSS_0x139_2_1= np.array([7.32, 8.97, 9.78, 10.45, 10.89, 11.45, 11.81,12.20,12.55,12.83])
SSS_0x11b_2_10= np.array([6.32, 7.53, 8.32, 8.64, 8.97, 9.34, 9.64,9.94,10.23,10.64])
BM_n_3 = np.array([11, 12, 12.8, 13.29, 13.85, 14.17, 14.72, 15.11, 15.37])
# BM_n_3 = np.array([11, 12, 12.8, 13.29, 13.85, 14.17, 14.72, 15.11, 15.37, 15.64, 16,16.5])
BM_n_2 = np.array([7.41, 8.08, 8.81, 9.15, 9.55, 9.81, 10.17])

# ipm_a_1_29_d4_bd17 = np.array([8.5, 8.8, 9.2, 9.7, 10.2, 10.6, 11, 11.5, 11.9, 12.3, 12.6, 13, 13.3, 13.7, 14, 14.4,16,])
# ipm_a_1_15_d3_bd1 = np.array([9, 9.3, 9.7, 10.2, 10.7, 11.1, 11.5, 12, 12.4, 12.7, 13, 13.4, 13.8, 14.1, 14.5, 14.8])
# ipm_a_1_83_d3_bd6 = np.array([8, 8.2, 8.5, 8.9, 9.3, 9.6, 10, 10.3, 10.6, 10.9, 11.2, 11.5, 11.8, 12.1, 12.4, 12.7])
# ipm_a_1_115_d2_bd1 = np.array([7.5, 7.8, 8.1, 8.4, 8.7, 9, 9.3, 9.6, 9.9, 10.2, 10.5, 10.7, 11, 11.3, 11.6, 11.9])
# ipm_a_1_2_d2_bd5 = np.array([9.2, 9.5, 9.9, 10.3, 10.7, 11.1, 11.5, 11.9, 12.2, 12.6, 12.9, 13.3, 13.6, 14, 14.3, 14.7])
# bm_n2_d2_bd8 = np.array([8.8, 9.1, 9.5, 9.9, 10.2, 10.6, 11, 11.3, 11.6, 12, 12.3, 12.6, 13, 13.3, 13.6, 14])
#_classic_test_patch,bmh,classic,fast,ggplot,grayscale,seaborn-v0_8这个风格不错
# plt.style.use('classic')
# ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background',
# 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind',
# 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted',
# 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk',
# 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
plt.figure(figsize=(6, 4))
# 绘制每一条曲线
plt.plot(noise_level_IPM_5_24, ipm_0x139_5_24, color='blue', marker="^", linestyle="-" ,label=r'IPM, $\alpha=(1,57), d=5, B_d=24$',linewidth=1.0)

plt.plot(noise_level_IPM_3_1, ipm_0x1a3_3_1, color='deeppink', marker="*", linestyle="-" ,label=r'IPM, $\alpha=(1,103), d=4, B_d=1$',linewidth=1.0)

plt.plot(noise_level_IPM_2_1, ipm_0x18b_2_1,  color='darkorange', marker="^", linestyle="-" ,label=r'IPM, $\alpha=(1,54), d=4, B_d=4$',linewidth=1.0)
plt.plot(noise_level_SSS_3_9, SSS_0x1dd_3_9, color='dodgerblue', marker=">", linestyle="-" ,label=r'SSS,  $d=3, B_d=9$',linewidth=1.0)
plt.plot(noise_level_SSS_2_1, SSS_0x139_2_1, color='deeppink', marker="*", linestyle="-" ,label=r'SSS, $d=2, B_d=1$',linewidth=1.0)

plt.plot(noise_level_SSS_2_10, SSS_0x11b_2_10,  color='darkorange', marker="^", linestyle="-" ,label=r'SSS, $ d=2, B_d=10$',linewidth=1.0)

plt.plot(noise_level_BM_n_3, BM_n_3 ,color='black',  linestyle="--",marker="o",   label=r'BM, $n=3, d=3, B_d=8$',linewidth=1)
plt.grid(True, linestyle='--', alpha=0.5)

# plt.plot(noise_level_BM_n_2, BM_n_2 ,color='black',  linestyle="--",marker="x",   label=r'BM, $n=2, d=2, B_d=8$',linewidth=1)
# plt.plot(noise_level, ipm_a_1_15_d3_bd1, 'b-^', label=r'IPM, $\alpha=(1,15), d=3, B_d=1$')
# plt.plot(noise_level, ipm_a_1_83_d3_bd6, 'orange-o', label=r'IPM, $\alpha=(1,83), d=3, B_d=6$')
# plt.plot(noise_level, ipm_a_1_115_d2_bd1, 'b-p', label=r'IPM, $\alpha=(1,115), d=2, B_d=1$')
# plt.plot(noise_level, ipm_a_1_2_d2_bd5, 'orange-^', label=r'IPM, $\alpha=(1,2), d=2, B_d=5$')
# plt.plot(noise_level, bm_n2_d2_bd8, 'k--p', label=r'BM, $n=2, d=2, B_d=8$')

# 设置图表标题和标签
plt.xlabel(r'Noise level: $\sigma^2$', fontsize=12)
plt.ylabel(r'Number of traces: log$_2(q)$', fontsize=12)
plt.xticks(x)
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
