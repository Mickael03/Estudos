import csv

from matplotlib import pyplot as plt
from datetime import datetime

path = 'C:/Users/Mickael/OneDrive/Repositorios/Livros/Curso Intensivo de Python/Parte - II/Visualização de dados/Death Valley/'
filename = 'death_valley.csv'

with open(path + filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Carregar todas as do arquivo em memória
    rows = list(reader)

# Lista com as temperaturas máximas, mínimas e datas
highs, lows, dates = [], [], []
for row in rows:
    try:
        highs.append(int(row[6]))
        lows.append(int(row[7]))
        dates.append(datetime.strptime(row[2], '%Y-%m-%d'))
    except ValueError:
        print(f"Faltando dados para {row[2]}")

# Gráfico de linha
plt.plot(dates, highs, c='red', label='Máximas')
plt.plot(dates, lows, c='blue', label='Mínimas')

# Ajusta formatação da data no eixo x
plt.gcf().autofmt_xdate()

# Configurações do gráfico
plt.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)
plt.title("Temperaturas no Vale da Morte", fontsize=16)
plt.xlabel('Data', fontsize=12)
plt.ylabel("Temperatura (F)", fontsize=12)
plt.legend()

plt.savefig(path[:] + 'highs_lows.png', dpi=600) # Salva a figura em um arquivo
plt.show()