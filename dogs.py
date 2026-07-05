import matplotlib.pyplot as plt
import numpy as np




# Как-нибудь попробуй реализовать через классы




plt.axis('equal')

dog_1 = np.array([-3, 3])
dog_2 = np.array([-3, -3])
dog_3 = np.array([3, -3])
dog_4 = np.array([3, 3])

t = 0.001
v = 1

x_help_1 = []
y_help_1 = []
x_help_2 = []
y_help_2 = []
x_help_3 = []
y_help_3 = []
x_help_4 = []
y_help_4 = []

i = 0 
while np.linalg.norm((dog_1 - dog_4)) > 0.001 :

    x_help_1 = np.append(x_help_1, dog_1[0])
    y_help_1 = np.append(y_help_1, dog_1[1])
    x_help_2 = np.append(x_help_2, dog_2[0])
    y_help_2 = np.append(y_help_2, dog_2[1])
    x_help_3 = np.append(x_help_3, dog_3[0])
    y_help_3 = np.append(y_help_3, dog_3[1])
    x_help_4 = np.append(x_help_4, dog_4[0])
    y_help_4 = np.append(y_help_4, dog_4[1])

    dog_1 = dog_1 + t * v * (dog_2 - dog_1) / np.linalg.norm((dog_2 - dog_1))
    dog_2 = dog_2 + t * v * (dog_3 - dog_2) / np.linalg.norm((dog_3 - dog_2))
    dog_3 = dog_3 + t * v * (dog_4 - dog_3) / np.linalg.norm((dog_4 - dog_3))
    dog_4 = dog_4 + t * v * (dog_1 - dog_4) / np.linalg.norm((dog_1 - dog_4))

plt.plot(x_help_1, y_help_1, 'r')
plt.plot(x_help_2, y_help_2, 'b')
plt.plot(x_help_3, y_help_3, 'g')
plt.plot(x_help_4, y_help_4, 'y')
plt.grid('major')
plt.show()