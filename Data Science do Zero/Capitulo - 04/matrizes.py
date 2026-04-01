A = [[1,2,3],
	 [4,5,6]]
	 
B = [[1,2],
	 [4,5],
	 [6,3]]
	 
def tamanho(A:list)->tuple:
	"Retorna o as dimensões de uma matriz"
	linhas = len(A)
	colunas = len(A[0])
	return (linhas,colunas)
	
def linha(A:list,i:int)->list:
	"Retorna uma linha especifica da matriz"
	return A[i]
	
def coluna(A:list,j:int)->list:
	"Retorna os elementos de uma coluna especifica da matriz"
	return [A_i[j] for A_i in A]

def fazer_matriz(linhas:int,colunas:int)->list:
	"Cria um matriz de linha X colunas"
	matriz = [ [input(f"Entre com elementos A{i}{j}: ") for j in range(colunas) ]
				for i in range(linhas)
				]
	
	return matriz

def matriz_diagonal(tamanho:int)->list:
	"Cria uma matriz diagonal de linhas(tamanho) X colunas(Tamanho)"
	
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
			
friendships = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4),
				(4, 5), (5, 6), (5, 7), (6, 8), (7, 8), (8, 9)]

friendships = [[0, 1, 1, 0, 0, 0, 0, 0, 0, 0], # user 0
				[1, 0, 1, 1, 0, 0, 0, 0, 0, 0], # user 1
				[1, 1, 0, 1, 0, 0, 0, 0, 0, 0], # user 2
				[0, 1, 1, 0, 1, 0, 0, 0, 0, 0], # user 3
				[0, 0, 0, 1, 0, 1, 0, 0, 0, 0], # user 4
				[0, 0, 0, 0, 1, 0, 1, 1, 0, 0], # user 5
				[0, 0, 0, 0, 0, 1, 0, 0, 1, 0], # user 6
				[0, 0, 0, 0, 0, 1, 0, 0, 1, 0], # user 7
				[0, 0, 0, 0, 0, 0, 1, 1, 0, 1], # user 8
				[0, 0, 0, 0, 0, 0, 0, 0, 1, 0]] # user 9

print(friendships[0][2] == 1) # True, 0 e 2 são amigos
print(friendships[0][8] == 1) # False, 0 e 8 não são amigos
print(friendships[5]) # Amigos de 5

friends_of_five = [i for i, friend in enumerate(friendships[5])
					if friend] # 1 no if = True / 0 no if = False
print(friends_of_five)
