import matplotlib.pyplot as plt
import numpy as np

# Define the matrix
matrix = np.array([[1, 0,1,1,1,1,1,1,], [0, 1,0,0,0,0,0,0]])

fig, ax = plt.subplots()
cax = ax.matshow(matrix, cmap="Blues")

# Annotate the matrix with numbers
for (i, j), val in np.ndenumerate(matrix):
    ax.text(j, i, f'{val}', ha='center', va='center')

plt.colorbar(cax)
plt.show()