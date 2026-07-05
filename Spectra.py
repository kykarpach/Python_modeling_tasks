import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.optimize import curve_fit

# Создаем массив значений x
x = np.linspace(-10, 10, 100)
# Пример функции, которую мы хотим аппроксимировать
y = np.exp(-0.1 * (x - 2)**2) + np.exp(-0.1 * (x + 2)**2) + 0.1 * np.random.normal(size=x.size)

# Определяем модель для суммы двух нормальных распределений
def mixture_model(x, mu1, sigma1, a1, mu2, sigma2, a2):
    return a1 * norm.pdf(x, mu1, sigma1) + a2 * norm.pdf(x, mu2, sigma2)

# Начальные параметры: mu1, sigma1, a1, mu2, sigma2, a2
initial_params = [2, 1, 1, -2, 1, 1]

# Оптимизация параметров
params, _ = curve_fit(mixture_model, x, y, p0=initial_params)

# Извлечение оптимизированных параметров
mu1, sigma1, a1, mu2, sigma2, a2 = params

# Получение значений распределений
y1_fit = a1 * norm.pdf(x, mu1, sigma1)
y2_fit = a2 * norm.pdf(x, mu2, sigma2)
y_combined_fit = mixture_model(x, *params)

# Визуализация всех функций на одном графике
plt.figure(figsize=(10, 6))

# Исходный график функции
plt.plot(x, y, label='Исходная функция', color='blue', linewidth=2)

# График первого нормального распределения
plt.plot(x, y1_fit, label='Первое нормальное распределение', color='red', linestyle='--')

# График второго нормального распределения
plt.plot(x, y2_fit, label='Второе нормальное распределение', color='green', linestyle='--')

# График суммы нормальных распределений
plt.plot(x, y_combined_fit, label='Сумма нормальных распределений', color='orange', linewidth=2)

# Настройки графика
plt.title('Аппроксимация функции суммой двух нормальных распределений')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid()
plt.tight_layout()

plt.show()
