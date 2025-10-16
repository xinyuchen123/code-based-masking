import matplotlib.pyplot as pltf
import numpy as np

scaling_factor =[0.5,5,10,30,50]#X轴数据，表示缩放因子 (X-bias)，有 5 个点：[0.5, 5, 10, 30, 50]。
#[[12,2,3]] XZZX twisted toric code
# scaling_factor =[0.5,5,10,30,50]
bposd1= [0.08833999999999997,0.08850000000000002,0.0928,0.0978, 0.09830000000000005]
bposd1_min=[0.07833999999999997,0.07850000000000002,0.0828,0.0978, 0.08830000000000005]
bposd1_max=[0.09833999999999997,0.09850000000000002,0.0988,0.0988, 0.09930000000000005]
RNBP1 = [0.01108333,(8+262)/(2*12000),(8+595)/(2*24000),(4+751)/(2*30000),(776)/(2*30000)]
# add hadamard_rotate
# bp = [0.12815,0.16042, 0.08350999999999997, 0.07401000000000002,0.07296999999999998]
bposd= [0.08833999999999997, 0.054400000000000004,0.0474,0.026000000000000023, 0.01759999999999995]
RNBP = [0.01108333,(131+130)/(2*24000),(221+221)/(2*48000),(123+122)/(2*48000),(87+82)/(2*48000)]


pltf.figure(figsize=(6,6))#设置图的大小为 6x6 英寸
pltf.xscale('log')#设置 X 轴和 Y 轴为对数刻度 (log-log scale)，这常用于数据变化跨度较大时的可视化。
pltf.yscale('log')
pltf.fill_between(scaling_factor, bposd1_min, bposd1_max, alpha=0.2, interpolate=True,linewidth=0,color='darkorange')
pltf.plot(scaling_factor, bposd1 , color='darkorange', marker="x", linestyle=":" , label="BP+OSD")
pltf.plot(scaling_factor, bposd , color='darkorange', marker="^", linestyle="-" ,label="BP+OSD-BIAS")
pltf.plot(scaling_factor, RNBP1 , color='deeppink', marker="x", linestyle=":" , label="NBP")

pltf.plot(scaling_factor, RNBP , color='deeppink', marker="p", linestyle="-" ,label="NBP-BIAS")


pltf.xlabel('X-bias, $B_X$',fontsize = 20)
pltf.ylabel('logical error rate',fontsize = 20)
pltf.tick_params(labelsize=20)
pltf.grid(True)
pltf.legend(prop={"size":20})
# pltf.margins(0)
pltf.tight_layout()
# pltf.savefig('./[[12,2,3]]/[[12,2,3]]_2_p=0.06_bias.eps', format='eps',dpi=300)
pltf.show()
pltf.close()