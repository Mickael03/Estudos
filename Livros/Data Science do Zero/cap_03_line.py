import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

years = [1950, 1960, 1970, 1980, 1990, 2000, 2010]
gdp = [300.2, 543.3, 1075.9, 2862.5, 5979.6, 10289.7, 1.3]

# Cria uma gráfico de linhas
plt.plot(years, gdp, color='green', marker='o', linestyle='solid')

# Adiciona um título
plt.title("GDP Nominal")

# Adiciona um rótulo ao eixo y
plt.ylabel("Bilhões de $")

# Salva o gráfico em um arquivo
plt.savefig(path + "/graficos/" + "cap_03_line.png")

# Exibe o gráfico
plt.show()
