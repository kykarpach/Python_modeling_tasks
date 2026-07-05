import numpy as np
import matplotlib.pyplot as plt

def E_qn(array, x, y, z):
    v = (x - array[0][0]) * array[0][3] * ((x - array[0][0]) ** 2 + (y - array[0][1]) ** 2 + (z - array[0][2]) ** 2) ** -1.5
    u = (y - array[0][1]) * array[0][3] * ((x - array[0][0]) ** 2 + (y - array[0][1]) ** 2 + (z - array[0][2]) ** 2) ** -1.5
    w = (z - array[0][2]) * array[0][3] * ((x - array[0][0]) ** 2 + (y - array[0][1]) ** 2 + (z - array[0][2]) ** 2) ** -1.5  
    
    for i in range(len(array) - 1):
        v += (x - array[i + 1][0]) * array[i + 1][3] * ((x - array[i + 1][0]) ** 2 + (y - array[i + 1][1]) ** 2 + (z - array[i + 1][2]) ** 2) ** -1.5
        u += (y - array[i + 1][1]) * array[i + 1][3] * ((x - array[i + 1][0]) ** 2 + (y - array[i + 1][1]) ** 2 + (z - array[i + 1][2]) ** 2) ** -1.5
        w += (z - array[i + 1][2]) * array[i + 1][3] * ((x - array[i + 1][0]) ** 2 + (y - array[i + 1][1]) ** 2 + (z - array[i + 1][2]) ** 2) ** -1.5
    return v, u, w

def E_2D(array, x, y):
    v = (x - array[0][0]) * array[0][3] * ((x - array[0][0]) ** 2 + (y - array[0][1]) ** 2 ) ** -1.5
    u = (y - array[0][1]) * array[0][3] * ((x - array[0][0]) ** 2 + (y - array[0][1]) ** 2 ) ** -1.5
    
    for i in range(len(array) - 1):
        if i == 2:
            continue
        else:
            v += (x - array[i + 1][0]) * array[i + 1][3] * ((x - array[i + 1][0]) ** 2 + (y - array[i + 1][1]) ** 2) ** -1.5
            u += (y - array[i + 1][1]) * array[i + 1][3] * ((x - array[i + 1][0]) ** 2 + (y - array[i + 1][1]) ** 2) ** -1.5
    
    return v, u

# m = int(input('Введите размер области отображения словых линий :'))
m = 3

x, y, z = np.meshgrid(np.linspace(-m, m, 3*m),
                      np.linspace(-m, m, 3*m),
                      np.linspace(-m, m, 3*m))

x2, y2 = np.meshgrid(np.linspace(-m, m, 10*m),
                      np.linspace(-m, m, 10*m))

f = open('text.txt', encoding = 'utf-8')

array = []
with open("text.txt") as f:
    for line in f:
        array.append([float(x) for x in line.split()])

v, u, w = E_qn(array, x, y, z)

v2, u2 = E_2D(array, x2, y2)

fig1 = plt.figure()
ax = fig1.add_subplot(111, projection='3d')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_zlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_xlim(-5, 5)
ax.quiver (x, y, z, v, u, w, length=1, normalize=True, color = '#2011af60')

fig2 = plt.figure()
ax1 = fig2.add_subplot(111)
qq = ax1.streamplot(x2, y2, v2, u2, density = 11, color = np.log2((u2**2 + v2**2)**0.5), cmap='jet')


for i in range(len(array)):
    ax1.scatter(array[i][0] , array[i][1])
fig2.colorbar(qq.lines, ax=ax1)
plt.show()

f.close()
