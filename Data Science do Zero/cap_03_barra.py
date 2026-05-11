from matplotlib import pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

movies = ["Annie Hall", "Ben-Hur", "Casablanca", "Gandhi", "West Side Story"]
num_oscars = [5, 11, 3, 8, 10]

# as barras do gráfico com as coordenadas x à esquerda [xs], alturas [num_oscars]
plt.bar(movies, num_oscars)
plt.title("Meus Filmes Favoritos")
plt.ylabel("Números de Premiações")

# Salva o gráfico em um arquivo
plt.savefig(path + '/graficos/' + "cap_3_barra.png")

# Plota o gráfico
plt.show()
