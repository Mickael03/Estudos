import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

test_1 = [99,90,85,97,80]
test_2 = [100,85,60,90,70]

fig, axs = plt.subplots(1,2,layout="constrained")

axs[0].scatter(test_1, test_2)
axs[0].set_title("Eixos não compatíveis")
axs[0].set_xlabel("Nota do teste 1")
axs[0].set_ylabel("Nota do teste 2")

axs[1].scatter(test_1, test_2)
axs[1].set_title("Eixos compatíveis")
axs[1].set_xlabel("Nota do teste 1")
axs[1].set_ylabel("Nota do teste 2")
axs[1].set_xlim([55,105])
axs[1].set_ylim([55,105])

plt.savefig(path + "/graficos/" + "cap_03_Comparação de escalas no scatter")
plt.show()
