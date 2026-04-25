import json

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
	 
# Funções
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

# Alterar o formanto da matriz com as relações de amizade
friendships = criar_matriz_amizade(friendships)
 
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

def matriz_diagonal(tamanho:int)->list:
	"""Cria uma matriz diagonal de linhas(tamanho) X colunas(Tamanho)"""
	
	# Verificar o tipo de dado
	if not isinstance(tamanho, int):
		raise TypeError("Os valores inseridos para definir o tamnaho devem se números")
		
	# Cria a matriz
	matriz = [ [ 1 if i==j else 0 for j in range(tamanho) ]
					for i in range(tamanho)
					]
	
	return matriz

data = [ [70,170,40],
			[65,120,26],
			[77,250,19]
			]
	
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
