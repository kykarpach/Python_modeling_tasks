from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

# Функции для преобразования дБ ↔ линейные единицы
def db_to_linear(db):
    return 10 ** (db / 10)

def linear_to_db(linear):
    return 10 * np.log10(linear)

# Загрузка данных
file_path = r'C:\Users\777\Desktop\Proga\Python\First_02.CSV'
data1 = pd.read_csv(file_path, skiprows=35, names=['Wavelength', 'Intensity1_db'])
file_path = r'C:\Users\777\Desktop\Proga\Python\Second_02.CSV'
data2 = pd.read_csv(file_path, skiprows=35, names=['Wavelength', 'Intensity2_db'])


# Преобразование в линейные единицы
data1['Intensity1_lin'] = db_to_linear(data1['Intensity1_db'])
data2['Intensity2_lin'] = db_to_linear(data2['Intensity2_db'])

# Расчет суммарной мощности на входе (в линейных единицах)
intensity0_lin = data1['Intensity1_lin'] + data2['Intensity2_lin']
data0 = pd.DataFrame({
    'Wavelength': data1['Wavelength'].values,
    'Intensity0_db': linear_to_db(intensity0_lin),
    'Intensity0_lin': intensity0_lin
})

# Расчет отношений мощностей (в линейных единицах)
ratio1_lin = data1['Intensity1_lin'] / data0['Intensity0_lin']
ratio2_lin = data2['Intensity2_lin'] / data0['Intensity0_lin']

# Создание фигуры
fig, (ax0, ax1, ax2) = plt.subplots(nrows=3, ncols=1, figsize=(12, 10), sharex=True)

# 1. График суммарной интенсивности на входе (в дБ)
ax0.plot(data0['Wavelength'], data0['Intensity0_db'], 'b-', linewidth=1.5)
ax0.set_title('Мощьность на входе делителя " Вт?"')
ax0.set_ylabel('дБ')
ax0.grid(True)
ax0.set_ylim(-100, 0)  # Типичный диапазон для оптических измерений
ax0.set_xlim(1100, 1750)

# 2. График отношения мощностей (выход1/вход)
ax1.plot(data1['Wavelength'], ratio1_lin, 'r-', linewidth=1.5)
ax1.set_title('Отношение мощностей: Выход1 / Вход')
ax1.set_ylabel('Отношение мощностей')
ax1.grid(True)
ax1.set_ylim(0, 1)
ax2.set_xlim(1100, 1750)


# 3. График отношения мощностей (выход2/вход)
ax2.plot(data2['Wavelength'], ratio2_lin, 'g-', linewidth=1.5)
ax2.set_title('Отношение мощностей: Выход2 / Вход')
ax2.set_xlabel('Длина волны, нм')
ax2.set_ylabel('Отношение мощностей')
ax2.grid(True)
ax2.set_ylim(0, 1)
ax2.set_xlim(1100, 1750)


plt.tight_layout()
plt.show()