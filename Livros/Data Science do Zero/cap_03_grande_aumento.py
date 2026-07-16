import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

mentions = [500,404]
years = [2013,2014]

fig, axs = plt.subplots(1,2,layout="constrained")

axs[0].bar(years, mentions, 0.8)
axs[0].set_xticks(years)
axs[0].set_ylim(350,550)
axs[0].set_ylabel("Números de vezes que ouvimos dizer 'Data Science'")
axs[0].set_xlabel("Ano")
axs[0].set_title("Olhe o 'grande Aumento'")

axs[1].bar(years, mentions, 0.8)
axs[1].set_xticks(years)
axs[1].set_yticks([i for i in range(0,600,50)])
axs[1].set_ylabel("Números de vezes que ouvimos dizer 'Data Science'")
axs[1].set_xlabel("Ano")
axs[1].set_title("Não tão grande agora")

plt.savefig(path + "/graficos/" + "cap_03_grande_aumento.png")
plt.show()
