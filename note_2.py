from matplotlib import pyplot as plt
import pandas as pd
import numpy as np


file_path = r'C:\Users\777\Desktop\Proga\Python\First.CSV'
data1 = pd.read_csv(file_path, skiprows=35, names=['Wavelength', 'Intensity1'])
file_path = r'C:\Users\777\Desktop\Proga\Python\Second.CSV'
data2 = pd.read_csv(file_path, skiprows=35, names=['Wavelength', 'Intensity2'])

data0 = pd.DataFrame({
    'Wavelength': data1['Wavelength'].values,
    'Intensity0': data1['Intensity1'].values + data2['Intensity2'].values
})

max0 = data0['Intensity0'].max()
print(max0)

ratio1 = data1['Intensity1'] / data0['Intensity0']
ratio2 = data2['Intensity2'] / data0['Intensity0']

fig, (ax0, ax1, ax2) = plt.subplots(nrows=3, ncols=1, figsize=(12, 7), sharex=True)

# График суммарной интенсивности на входе
ax0.plot(data0['Wavelength'], data0['Intensity0'], 'b-', linewidth=1.5)
ax0.set_title('На входе делителя')
ax0.set_ylabel('ДБ')
ax0.grid(True)
# ax0.set_xlim(1350, 1650)
ax0.set_ylim(-400, 50)

# График отношения первого выхода ко входу
ax1.plot(data1['Wavelength'], ratio1, 'r-', linewidth=1.5)
ax1.set_title('First')
ax1.set_ylabel('Отношение: Выход1 / Вход')
ax1.grid(True)
ax1.set_ylim(0, 1)  # Ограничение для отношений

# График отношения второго выхода ко входу
ax2.plot(data2['Wavelength'], ratio2, 'g-', linewidth=1.5)
ax2.set_title('Second')
ax2.set_ylabel('Отношение: Выход2 / Вход')
ax2.set_xlabel('Длина волны, нм')
ax2.grid(True)
ax2.set_ylim(0, 1)  # Ограничение для отношений




plt.tight_layout()
plt.show()