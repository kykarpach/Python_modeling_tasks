import numpy as np
from scipy.stats import skew, kurtosis

# Данные выборки
x = np.array([1, -1, 2, 0, 3, 6, 5, 3, 2])

# Вычисление асимметрии
asymmetry = skew(x)

# Вычисление эксцесса
excess = kurtosis(x)

# Вывод результатов
print(f"Выборочная асимметрия: {asymmetry:.4f}")
print(f"Выборочный эксцесс: {excess:.4f}")
