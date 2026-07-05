from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

# Функции для преобразования дБ ↔ линейные единицы
def db_to_linear(db):
    return 10 ** (db / 10)

def linear_to_db(linear):
    return 10 * np.log10(linear)

# Загрузка данных
file_path = r'C:\Users\777\Desktop\Proga\Python\First.CSV'
data1 = pd.read_csv(file_path, skiprows=35, names=['Wavelength', 'Intensity1_db'])
file_path = r'C:\Users\777\Desktop\Proga\Python\Second.CSV'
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

# Фильтрация данных для диапазона 1470-1650 нм
mask = (data0['Wavelength'] >= 1470) & (data0['Wavelength'] <= 1650)
data0_filtered = data0[mask]
data1_filtered = data1[mask]
data2_filtered = data2[mask]
ratio1_filtered = ratio1_lin[mask]
ratio2_filtered = ratio2_lin[mask]

# График 1: Суммарный сигнал (Вт)
plt.figure(1, figsize=(10, 6))
plt.plot(data0_filtered['Wavelength'], data0_filtered['Intensity0_lin'], 'b-', linewidth=1.5)
plt.title('Сигнал на входе')
plt.xlabel('Длина волны, нм')
plt.ylabel('Мощность, Вт')
plt.grid(True)
plt.tight_layout()

# График 2: Отношение мощностей (выход1/вход)
plt.figure(2, figsize=(10, 6))
plt.plot(data1_filtered['Wavelength'], ratio1_filtered, 'r-', linewidth=1.5)
plt.title('Отношение мощностей: Порт1 / Порт входа')
plt.xlabel('Длина волны, нм')
plt.ylabel('Отношение мощностей')
plt.grid(True)
plt.ylim(0, 1)

# Добавляем горизонтальную линию на уровне 0.882
plt.axhline(y=0.882, color='black', linestyle='--', linewidth=1)
plt.text(1470, 0.882*1.02, '0.882', color='r')

plt.tight_layout()

# График 3: Отношение мощностей (выход2/вход)
plt.figure(3, figsize=(10, 6))
plt.plot(data2_filtered['Wavelength'], ratio2_filtered, 'g-', linewidth=1.5)
plt.title('Отношение мощностей: Порт2 / Порт входа')
plt.xlabel('Длина волны, нм')
plt.ylabel('Отношение мощностей')
plt.grid(True)
plt.ylim(0, 1)

# Добавляем горизонтальную линию на уровне 0.118
plt.axhline(y=0.118, color='b', linestyle='--', linewidth=1)
plt.text(1470, 0.118*1.02, '0.118', color='black')

plt.tight_layout()
plt.show()