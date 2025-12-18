import csv

from matplotlib import pyplot as plt

path = 'C:/Users/Mickael/OneDrive/Repositorios/Livros/Curso Intensivo de Python/Parte - II/Visualização de dados/'
filename = 'sitka_weather.csv'

with open(path + filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Lista com as temperaturas máximas
    highs = []
    n = 0
    for row in reader:
        n += 1
        if row[7] != '': # Verifica se a célula não está vazia
            highs.append(int(row[7]))


# Lista dos índice de cada coluna
for index, column_header in enumerate(header_row):
    print(index, column_header)

# Print de informações básicas da temperatura
print(f'Número de dias observados: {n}')
print(f'Número da dias validos: {len(highs)}')
print(f'Temperatura máxima observada: {max(highs)}')
print(f'Temperatura minima observada: {min(highs)}')

# Subplots
fig, ax = plt.subplots(2,1)

# Ajusta espaçameno entre os subplots
plt.subplots_adjust(hspace=0.5)

# Gráfico de linha
ax[0].plot(highs, c='red')
ax[0].set_title("Temperaturas Máximas Diárias", fontsize=12)
ax[0].set_xlabel('', fontsize=10)
ax[0].set_ylabel("Temperatura (F)", fontsize=10)
ax[0].set_yticks(range(15, 81, 10))
ax[0].tick_params(axis='both', which='major', labelsize=10)

# Histograma
ax[1].hist(highs, bins=7, edgecolor='black')
ax[1].set_title("Distribuição das Temperaturas Máximas", fontsize=12)
ax[1].set_xlabel('', fontsize=10)
ax[1].set_xticks(range(17, 81, 7))
ax[1].set_ylabel("Frequência Absoluta", fontsize=10)
ax[1].tick_params(axis='both', which='major', labelsize=10)

plt.show()

