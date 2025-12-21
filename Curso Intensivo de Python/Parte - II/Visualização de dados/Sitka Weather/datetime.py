import csv
import matplotlib.pyplot as plt

from datetime import datetime

path = 'C:/Users/Mickael/OneDrive/Repositorios/Livros/Curso Intensivo de Python/Parte - II/Visualização de dados/Sitka Weather/'
filename = 'sitka_weather.csv'

with open(path + filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Carregar todas as do arquivo em memória
    rows = list(reader)

# Lista com as temperaturas máximas
highs = []
for row in rows:
    if row[7] != '': # Remove linhas com temperaturas faltantes
        highs.append(int(row[7]))

# Lista com as temperaturas mínimas
lows = []
for row in rows:
    if row[7] != '': # Remove linhas com temperaturas faltantes
        lows.append(int(row[8]))

# Lista com as datas
dates = []
for row in rows:
    if row[7] != '': # Elimina linhas com temperaturas faltantes
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        dates.append(current_date)

plt.plot(dates, highs, c='red', label='Máximas')
plt.plot(dates, lows, c='blue', label='Mínimas')
plt.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1) # Sombreamento do gráfico
plt.title("Temperaturas Máximas e Mínimas Diárias", fontsize=16)
plt.gcf().autofmt_xdate() # Ajusta formatação da data no eixo x
plt.legend() # Aplica a legenda"""

plt.savefig(path[:] + 'datetime.png', dpi=600) # Salva a figura em um arquivo

plt.show()