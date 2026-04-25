import matplotlib.pyplot as plt
import math

height_weight_age = [70, 170, 40]
grades = [95, 80, 75, 62]

v = [1,2]
w = [2,2]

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
	return math.sqrt(quadrado_da_distância(v,w))
	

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

plt.show()

plt.savefig("Projeção.png")
