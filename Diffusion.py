import time
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.animation import ArtistAnimation
import numpy as np


N = 100000 # Кол-во частиц
h = 0.5 # Шаг 

vx = np.random.normal(0, h, N)
vy = np.random.normal(0, h, N)
vz = 0
Maxwell = (vx ** 2 + vy ** 2 + vz ** 2)

#Maxwell = np.array([])
#for i in range(N):
#    Maxwell = np.append(Maxwell, (vx[i] ** 2 + vy[i] ** 2)**0.5)
#!!!!!!!!!!!!!!!!!!!!!!!!!!!ПОЗОР!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# fig1, ax1 = plt.subplots()
# ax1.hist(vx,bins=205)

fig2, ax2 = plt.subplots()
ax2.hist(Maxwell, bins=200)

plt.show()
