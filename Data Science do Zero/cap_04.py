import json
import math
import matplotlib.pyplot as plt

def criar_matriz_amizade(lista_pares:list[list])->list[list]:
	"""Cria uma matriz de amizade entre os usuários"""
	
	# Descobrir o maior id para definir o tamanho da matriz
	max_id = max(max(par) for par in lista_pares)
	n = max_id + 1  # +1 porque os ids começam em 0
	
	# Inicializar matriz n x n com zeros
	matriz = [[0] * n for _ in range(n)]
	
	# Preencher com 1 onde há amizade
	for par in lista_pares:
		matriz[par[0]][par[1]] = 1
		matriz[par[1]][par[0]] = 1  # amizade bidirecional
	
	return matriz

def tamanho(A:list)->tuple:
	"""Retorna o as dimensões de uma matriz"""
	linhas = len(A)
	colunas = len(A[0])
	return (linhas,colunas)
	
def linha(A:list,i:int)->list:
	"""Retorna uma linha especifica da matriz"""
	return A[i]
	
def coluna(A:list,j:int)->list:
	"""Retorna os elementos de uma coluna especifica da matriz"""
	return [A_i[j] for A_i in A]

def fazer_matriz(linhas:int,colunas:int)->list:
	"""Cria um matriz de linha X colunas"""
	matriz = [ [input(f"Entre com elementos A{i}{j}: ") for j in range(colunas) ]
				for i in range(linhas)
				]
	
	return matriz

def matriz_diagonal(tamanho:int)->list[list]:
	"""Cria uma matriz diagonal de linhas(tamanho) X colunas(Tamanho)"""
	
	# Verificar o tipo de dado
	if not isinstance(tamanho, int):
		raise TypeError("Os valores inseridos para definir o tamnaho devem se números")
		
	# Cria a matriz
	matriz = [ [ 1 if i==j else 0 for j in range(tamanho) ]
					for i in range(tamanho)
					]
	
	return matriz

def soma_vetorial(v:list, w:list) -> list:
	"""Soma de dois vetores"""
	if len(v)!=len(w):
		raise ValueError("Vetores de tamanho diferentes")
	try:
		return [i+j for i,j in zip(v,w)]
	except TypeError:
		raise TypeError("Soma de determinados compomentes não é possível")

def subtracao_vetorial(v:list, w:list) -> list:
	"""Subtração de dois vetores"""
	if len(v)!=len(w):
		raise ValueError("Vetores de tamanho diferentes")
	try:
		return [i-j for i,j in zip(v,w)]
	except TypeError:
		raise TypeError("Subtração de determinados compomentes não é possível")

def somatorio_vetorial(vetores:list) -> list:
	"""Soma dois vetores"""
	resultado = vetores[0]
	for vetor in vetores[1:]:
		resultado = soma_vetorial(resultado, vetor)
	return resultado

def multiplicacao_escalar(constante:float,vetor:list)->list:
	"""Retorna um vetor multiplicado por um escalar"""
	if not isinstance(constante, (int,float)):
		raise ValueError("Constante de multiplicação não é um número")
	return [constante*v_i for v_i in vetor]
	
def vetor_medio(vetores:list)->list:
	"""Retorna um vetor médio, soma todos vetores e divide pela quantidade"""
	return multiplicacao_escalar(1/len(vetores),somatorio_vetorial(vetores))
	
def produto_escalar(v:list,w:list)->float:
	"""Produto escalar de dois vetores"""
	if len(v) != len(w):
		raise ValueError("Vetores de tamanhos diferentes")
	try:
		produto_dos_termos = [i*j for i,j in zip(v,w)]
		return sum(produto_dos_termos)
	except TypeError:
		raise TypeError("Os componentes devem ser números")

def soma_dos_quadrados(vetor:list)->float:
	"""Soma dos quadrados do compomente de um vetor"""
	return produto_escalar(vetor,vetor)

def modulo(vetor:list)->float:
	"""Modulo de um vetor"""
	return math.sqrt(soma_dos_quadrados(vetor))
	
def quadrado_da_distancia(v:list,w:list)->float:
	"""Subtrair dois vetores e retorna o quadrado das compomentes"""
	return soma_dos_quadrados(subtracao_vetorial(v,w))
	
def distancia(v:list,w:list)->float:
	"""Retorna a distância entre dois vetores"""
	return math.sqrt(quadrado_da_distancia(v,w))
	
if __name__ == "__main__": # Garante somente a execução diretamente
		
	# Caminho absoluto
	path = "R:/Livros/Data Science do Zero/arquivos/"

	# Lendo o arquivo JSON
	with open(path + "friendships.json", "r", encoding="utf-8") as friendships:
		friendships = json.load(friendships)

	with open(path + "users_atual.json", "r", encoding="utf-8") as users_atual:
		users_atual = json.load(users_atual)

	# Matriz qualquer
	A = [[1,2,3],
		 [4,5,6]]
		 
	B = [[1,2],
		 [4,5],
		 [6,3]]
		 
	data = [ [70,170,40],
				[65,120,26],
				[77,250,19]
				]

	# Alterar o formanto da matriz com as relações de amizade
	friendships = criar_matriz_amizade(friendships)
	 
		
	print(friendships[0][2] == 1) # True, 0 e 2 são amigos
	print(friendships[0][8] == 1) # False, 0 e 8 não são amigos
	print(friendships[5]) # Amigos de 5

	friends_of_five = [i for i, friend in enumerate(friendships[5])
						if friend] # 1 no if = True / 0 no if = False

	print(friends_of_five)

	# Inseri as nova matriz com as amizades de cada usuário
	for i,user in enumerate(users_atual):
		user['friends'] = friendships[i]
		
	# Salvar arquivo json
	with open(path + "friendships_new.json", "w", encoding="utf-8") as f: # Nova matriz com as amizades
		json.dump(friendships, f, ensure_ascii=False, indent=4)
		
	with open(path + "users_atual.json", "w", encoding="utf-8") as f: # Atualização os usuários
		json.dump(users_atual, f, ensure_ascii=False, indent=4)
		
		
	# Vetores
	height_weight_age = [70, 170, 40]
	grades = [95, 80, 75, 62]

	v = [1,2]
	w = [2,2]

	fig, axs = plt.subplots(1,2,layout="constrained")

	axs[0].arrow(0, 0, v[0], v[1], head_width=0.05, head_length=0.1,ec='blue',fc='blue', label="v")
	axs[0].arrow(v[0],v[1],w[0],w[1], head_width=0.05, head_length=0.1,ec='green',fc='green', label="w")
	axs[0].arrow(0,0,v[0]+w[0],v[1]+w[1], head_width=0.05, head_length=0.1,ec='red',fc='red', label="Soma")
	axs[0].set_title("Soma de dois vetores")
	axs[0].legend()

	a=(1.2,2.4)
	axs[1].arrow(0, 0, v[0], v[1], head_width=0.05, head_length=0.1,ec='blue',fc='blue', label="v")
	axs[1].arrow(0,0,w[0],w[1], head_width=0.05, head_length=0.1,ec='green',fc='green', label="w")
	axs[1].plot([v[0],a[0],w[0]],[v[1],a[1],w[1]], linestyle='--', label='Projeção')
	axs[1].set_title("Projeção Escalar")
	axs[1].legend()
	
	plt.savefig(path + "graficos/" + "cap_04_Projeção.png")
	plt.show()
