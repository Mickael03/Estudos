import csv

from matplotlib import pyplot as plt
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


# Lista dos índice de cada coluna
for index, column_header in enumerate(header_row):
    print(index, column_header)

# Print de informações básicas da temperatura
print(f'Número de dias observados: {len(rows)}')
print(f'Número da dias invalidos: {len(rows) - len(highs)}')
print(f'Temperatura máxima observada: {max(lows)}')
print(f'Temperatura minima observada: {min(lows)}')

# Subplots
fig, ax = plt.subplots(2,1)

# Ajusta espaçameno entre os subplots
plt.subplots_adjust(hspace=0.5)

# Titulo geral da figura
fig.suptitle("Distribuição das Temperaturas em Sitka", fontsize=16, y=1)

# Histograma da temperatura máxima
ax[0].hist(highs, bins=7, edgecolor='black')
ax[0].set_title("Máximas", fontsize=12)
ax[0].set_xlabel('', fontsize=10)
ax[0].set_xticks(range(17, 81, 7))
ax[0].set_ylabel("Frequência Absoluta", fontsize=10)
ax[0].tick_params(axis='both', which='major', labelsize=10)

# Histograma das temperaturas mínimas
ax[1].hist(lows, bins=7, edgecolor='black')
ax[1].set_title("Mínimas", fontsize=12)
ax[1].set_xlabel('', fontsize=10)
ax[1].set_xticks(range(12, 62, 7))
ax[1].set_ylabel("Frequência Absoluta", fontsize=10)
ax[1].tick_params(axis='both', which='major', labelsize=10)

plt.savefig(path[:] + 'highs_lows.png', dpi=600, bbox_inches='tight') # Salva a figura em um arquivo

plt.show()