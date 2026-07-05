import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.optimize import curve_fit

x = np.linspace(-25, 800, 3000)
our_funcshion = 200 * norm.pdf(x, 300, 20) + 200 * norm.pdf(x, 600, 180)


def model(x, mu1, sigma1, a1, mu2, sigma2, a2):
    return a1 * norm.pdf(x, mu1, sigma1) + a2 * norm.pdf(x, mu2, sigma2)

initial_params = [77, 255, 3, 77, 488, 7]

parameners, _  = curve_fit(model, x, our_funcshion, p0=initial_params)

mu1, sigma1, a1, mu2, sigma2, a2 = parameners

y_first = a1 * norm.pdf(x,mu1, sigma1)
y_second = a2 * norm.pdf(x, mu2, sigma2)

y_first_max = max(a1 * norm.pdf(x,mu1, sigma1))
y_second_max = max(a2 * norm.pdf(x, mu2, sigma2))

fig, ax1 = plt.subplots()

#Первое график

ax1.set_title('Начальная функция - сумма нормальных Гауссов')
ax1.plot(x, our_funcshion, color="red")
ax1.plot(x,y_first, color="black",linestyle="--")
ax1.plot(x,y_second, color="black", linestyle="--")

ax1.vlines(mu1, 0, y_first_max, color='purple', linestyle = "--") 
ax1.vlines(mu2, 0, y_second_max, color='purple', linestyle = "--") 

plt.show()