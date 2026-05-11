import matplotlib.pyplot as plt

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

# Lista de valores
grades = [83,95,91,87,70,0,85,82,100,67,73,77,0]

# Função para grade 
decile = lambda grade: grade // 10 * 10

# Valor médio do intervalo
grades = [decile(grade) for grade in grades]
grades.sort() # Ordenar em ordem crescente

# Frequência dos valores
histograma = {}
for grade in grades:
	if str(grade) not in histograma.values():
		histograma[str(grade)] = grades.count(grade)

# Valor no eixo x
x = [int(key) for key in histograma.keys()]
# Valor no eixo y
y = histograma.values()

# Gráfico de barras
plt.bar(x,y,width=8)

# Configurações dos gráfico
plt.xticks([i for i in range(0,110,10)])
plt.yticks([0,1,2,3,4])
plt.grid(True)
plt.ylabel("Número de Alunos")
plt.xlabel("Proximidade")
plt.title("Distribuição das Notas do Teste 1")

# Salva o gráfico
plt.savefig(path + "/graficos/" + "cap_03_histograma.png")

# Mostrar o gráfico
plt.show()
