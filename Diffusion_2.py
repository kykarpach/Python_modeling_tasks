import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


dt = 1
the_end_of_time = 1000
number_of_partitions = int(the_end_of_time / dt)
scale = 100
number_of_particles = 1000
loc_x, loc_y = 0, 0
standard_deviation = 1
expected_value = 0
bins = 10


def creating_a_random_coordinate():
    dx = np.random.normal(loc_x, standard_deviation, the_end_of_time - 1)
    dy = np.random.normal(loc_y, standard_deviation, the_end_of_time - 1)

    x = np.concatenate((np.zeros(1), np.cumsum(dx)))
    y = np.concatenate((np.zeros(1), np.cumsum(dy)))

    return x, y


coordinates = np.zeros((number_of_particles, 2, number_of_partitions))
trajectories = []

def get_cmap(n, name='hsv'):
    return plt.cm.get_cmap(name, n)
cmap = get_cmap(number_of_particles)

fig1 = plt.figure()
ax1 = plt.axes(xlim=(-scale, scale), ylim=(-scale, scale))
ax1.set_aspect('equal')
ax1.set_title('Блуждание частиц')

for i in range(number_of_particles):
    coordinates[i] = creating_a_random_coordinate()
    traj, = ax1.plot([], [], color=cmap(i))
    trajectories += [traj]


def trajectories_animate(i):
    for k in range(number_of_particles):
        trajectories[k].set_data(coordinates[k][0, :i], coordinates[k][1, :i])

    return *trajectories,
animation1 = FuncAnimation(fig1, trajectories_animate, frames=int(the_end_of_time), interval=100, blit=True)

x = coordinates[:, 0, :]
y = coordinates[:, 1, :]

r =( x**2 + y**2)**(1/2)
r2 = (x**2 + y**2)
time = np.zeros(number_of_partitions)


for i in range(0, number_of_partitions-1):
    time[i+1] = time[i]+1

fig2 = plt.figure()
ax2 = fig2.add_subplot()
fig2.subplots_adjust(top=0.85)
for j in range(0, number_of_particles):
    plt.scatter(time, s, color=cmap(j), s=2)

fig3 = plt.figure()
ax3 = fig3.add_subplot()
fig3.subplots_adjust(top=0.85)
for j in range(0, number_of_particles):
    plt.scatter(time, s2, color=cmap(j), s=2)

time = np.zeros((number_of_partitions))




plt.show()