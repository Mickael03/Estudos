import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

variance = [2**i for i in range(9)]
bias_squared = [256/2**i for i in range(9)]
total_error = [x + y for x,y in zip(variance,bias_squared)]
xs = [i for i, _ in enumerate(variance)]

plt.plot(xs, variance, 'g-', label='variance')
plt.plot(xs, bias_squared, 'r-', label='bias^2')
plt.plot(xs, total_error, 'b:', label='total error')

plt.legend(loc=9)
plt.xlabel("Complexidade")
plt.title("Compromisso entre Polarização e Variância")
plt.savefig(path + "/graficos/" + "cap_03_Gráfico de linha.png")
plt.show()
