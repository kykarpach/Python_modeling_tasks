import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Загрузка данных
file_path1 = r'C:\Users\777\Desktop\Proga\Python\First_02.CSV'
data1 = pd.read_csv(file_path1, skiprows=35, names=['Wavelength1', 'Intensity1'])
file_path2 = r'C:\Users\777\Desktop\Proga\Python\Second_02.CSV'
data2 = pd.read_csv(file_path2, skiprows=35, names=['Wavelength2', 'Intensity2'])

# Нахождение максимумов
max1 = data1['Intensity1'].max()
max2 = data2['Intensity2'].max()
print(f"Максимум первого графика: {max1}")
print(f"Максимум второго графика: {max2}")

# Функция для создания графика
def create_plot(figure_num, data, wavelength_col, intensity_col, color, title, max_value):
    plt.figure(figure_num, figsize=(10, 6))
    
    # Построение графика
    plt.plot(data[wavelength_col], data[intensity_col], linewidth=1, color=color, label=title)
    
    # Горизонтальная линия максимума
    plt.axhline(y=max_value, color='black', linestyle='--', alpha=0.5)
    
    # Подпись значения максимума
    plt.text(data[wavelength_col].max(), max_value, f"{max_value:.2f} dB", 
             ha='right', va='center', backgroundcolor='white')
    
    # Настройки графика
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.xlabel('Ox (нм)')
    plt.ylabel('Oy (дБ)')
    plt.ylim(-150, 50)
    plt.title(f"{title}")
    plt.legend()

# Создание графиков
create_plot(1, data1, 'Wavelength1', 'Intensity1', 'b', 'Порт 1', max1)
create_plot(2, data2, 'Wavelength2', 'Intensity2', 'g', 'Порт 2', max2)

plt.show()