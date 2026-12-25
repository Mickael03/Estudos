import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

friends = [70, 65, 72, 63, 71, 64, 60, 64, 67]
minutes = [175, 170, 205, 120, 220, 130, 105, 145, 190]
labels = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]

plt.scatter(friends, minutes)

# texto explicativo nos pontos
for label, friend_count, minute_count in zip(labels, friends, minutes):
    plt.annotate(label,
                 xy=(friend_count, minute_count),
                 xytext=(5, -5),
                 textcoords="offset points"
                 )

plt.title("Minutes Diários vs Números de amigos")
plt.xlabel("Número de amigos")
plt.ylabel("Minutos diários passados no site")
plt.savefig(path + "/graficos/" + "cap_03_Gráfico de Dispersão")
plt.show()
