import numpy as np
import matplotlib.pyplot as plt

array_frequency = np.array([100, 200, 500, 1 * 10**3, 2 * 10**3, 5 * 10**3, 10 * 10**3, 20 * 10**3, 50 * 10**3, 100 * 10**3, 200 * 10**3, 500 * 10**3, 1 * 10**6, 2 * 10**6, 5 * 10**6])

array_U_in_R2_10k = np.array([84 * 10**-3] * 15)

array_U_out_R2_10k = np.array([93 * 10**-2, 94 * 10**-2, 94 * 10**-2, 96 * 10**-2, 96 * 10**-2, 96 * 10**-2, 102 * 10**-2, 102 * 10**-2,  100 * 10**-2, 86 * 10**-2, 66 * 10**-2, 340 * 10**-3, 200 * 10**-3, 140 * 10**-3, 120 * 10**-3, ])

array_U_in_R2_100k = np.array([68 * 10**-3] * 15)

array_U_out_R2_100k = np.array([ 7, 7, 7, 7, 7, 7, 6, 4.6, 2.2, 1.4, 0.8, 0.6, 400 * 10**-3, 400 * 10**-3, 400 * 10**-3,])

array_K_R2_10k = np.array([])
array_K_R2_100k = np.array([])

i = 0
while i <= 14:
    array_K_R2_10k = np.append(array_K_R2_10k, array_U_out_R2_10k[i] / 84 * 10**-3)
    i += 1

j = 0
while j <= 14:
    array_K_R2_100k = np.append(array_K_R2_100k, array_U_out_R2_100k[j] / 68 * 10**-3)
    j += 1

print(array_K_R2_10k)

ax = plt.subplot(1,1,1)
ax.semilogx(array_frequency, array_K_R2_10k, 'o')  # Коэф усиления 10к
ax.semilogx(array_frequency,array_K_R2_100k, 'g') # Коэф усиления 100к
# plt.plot(array_frequency,array_U_out_R2_10k, 'b') # АЧХ 10к
# plt.plot(array_frequency,array_U_out_R2_100k, 'r') # АЧХ 100к

#Сетка
ax.grid('major')


#Оси
# ax.title('Амплитудно - частотная харрактеристика или зависимость коэф усиления от частоты')
# ax.ylabel(' U out ', fontsize=16)
# ax.xlabel('Частота ', fontsize=16)


# plt.xlim(-10 * 10**4 , 5.3 * 10**6)
# plt.ylim(0, 7.5)



plt.show()











