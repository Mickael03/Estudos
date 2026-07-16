from collections import Counter
from random import randint
from math import sqrt

import json
import matplotlib.pyplot as plt

def media(lista:list[float])->float:
	"""Media de uma lista de valores númericos"""
	if not lista:
		raise ValueError("Lista vazia")
	return sum(lista)/len(lista)

def mediana(lista:list[float])->float:
	"""Retorna a mediana de uma lista de valores"""
	if not lista:
		raise ValueError("Lista vazia")
		
	lista = sorted(lista)
	n = len(lista)

	return lista[n//2] if n % 2 != 0 else (lista[n//2-1] + lista[n//2])/2

# Explicação pendente
def quantile(lista:list[float],p:float)->float:
	"""Retorna o quantil p (0<=p<=1) com interpolação linear"""
	if not 0 <= p <= 1 :
		raise ValueError("p deve estar entre 0 e 1")
	if not lista:
		raise ValueError("Lista vazia")
	
	lista = sorted(lista)
	tamanho = len(lista)
	
	# Caso de um único elemento
	if tamanho == 1:
		return lista[0]
		
	# Caso exatos de borda
	if p == 0:
		return lista[0]
	if p == 1:
		return lista[-1]
	
	posicao = p*(tamanho - 1)
	inferior = int(posicao)
	superior = min(inferior+1,tamanho-1)
	
	# Caso inferior sendo igual a superior
	if inferior == superior:
		return lista[inferior]
		
	a = (lista[superior] - lista[inferior])/((superior-inferior)/(tamanho-1))
	b = lista[inferior] - a*(inferior/(tamanho-1))
	
	return a*p+b
	
def moda(x:list)->list:
	"""Retorna a moda de uma lista de valores, retorna [] se lista vazia"""
	if not x:
		return []
	counts = Counter(x)
	maximo = max(counts.values())
	return [valor for valor, count in counts.items()
				if count == maximo]
	
def amplitude(lista:list)->float:
	"""Determina a amplitude de um conjunto de dados"""
	if not lista:
		raise ValueError("Lista vazia")
	return max(lista)-min(lista)

def diferenca_da_media(lista:list[float])->list[float]:
	"""Retorna uma lista de valores de forma que termos os valor menos a média dos valores"""
	average = media(lista)
	return [x - average for x in lista]
	
def soma_dos_quadrados(lista:list[float])->float:
	"""Soma o quadrado dos termos de uma lista"""
	quadrados = [i**2 for i in lista]
	return sum(quadrados)
	
def variancia(lista:list[float], populacional:bool=True)->float:
	"""
	Variância de uma lista de dados numéricos
	Se populacional = True, retorna a variância pupulacional
	Se populacional = False, retorna a variância amostral
	"""
	diferencas = diferenca_da_media(lista)
	soma = soma_dos_quadrados(diferencas)
	
	if populacional:
		return soma/len(lista)
	else:
		if len(lista) < 2:
			raise ValueError("Não e possível calcular variância amostral com menos de 2 elementos")
		return soma/(len(lista)-1)

def desvio_padrao(lista:list[float], populacional:bool=True)->float:
    """
    Calcula o desvio padrão de uma lista de dados numéricos.
    Se populacional=True, retorna o desvio padrão populacional.
    Se populacional=False, retorna o desvio padrão amostral.
    """
    return sqrt(variancia(lista, populacional))

def distancia_interquartil(lista:list[float])->float:
	"""Calcula a distância entre quartil 75% e 25%"""
	return quantile(lista,0.75) - quantile(lista,0.25)
	
def produto_escalar(v:list[float],w:list[float])->float:
	"""Produto escalar de dois vetores"""
	if len(v) != len(w):
		raise ValueError("Vetores de tamanhos diferentes")
	
	produto_dos_termos = [a*b for a,b in zip(v,w)]
	return sum(produto_dos_termos)

def covariancia(x:list[float], y:list[float], populacional:bool=True)->float:
	"""
	Covariância de duas variaveis
	Se populacional=True, retorna o desvio padrão populacional.
    Se populacional=False, retorna o desvio padrão amostral.
	"""
	if len(x) != len(y) or not x:
		raise ValueError("Vetores vazios pu de tamnho diferentes")
	tamanho = len(x)
	dif_x = diferenca_da_media(x)
	dif_y = diferenca_da_media(y)
	if populacional:
		return produto_escalar(dif_x, dif_y)/tamanho
	else:
		return produto_escalar(dif_x, dif_y)/(tamanho-1)

def correlacao(x:list[float], y:list[float], populacional:bool=True)->float:
	"""
	Correlação de duas variáveis
	Se populacional=True, retorna o desvio padrão populacional.
	Se populacional=False, retorna o desvio padrão amostral.
	"""
	if len(x) != len(y) or not x:
		raise ValueError("Vetores vazios pu de tamnho diferentes")
		
	std_x = desvio_padrao(x, populacional)
	std_y = desvio_padrao(y, populacional)
	if std_x > 0 and std_y > 0:
		return covariancia(x, y, populacional)/(std_x*std_y)
	else:
		return float("0")

if __name__ == "__main__": # Garante somente a execução diretamente
	
	# Caminho absoluto
	path = "R:/Livros/Data Science do Zero/arquivos/"
		
	# Abrir os arquivo json
	users = json.load(open(path + "users.json", encoding="utf-8"))

	print(users)

	numeros_amigos = [100.0,49,41,40,25,21,21,19,19,18,18,16,15,15,15,15,14,14,
					13,13,13,13,12,12,11,10,10,10,10,10,10,10,10,10,10,10,10,
					10,10,10,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,
					8,8,8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,
					6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,
					5,5,5,5,5,5,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,3,3,
					3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,
					2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
					1]

	minutos_diarios = [1,68.77,51.25,52.08,38.36,44.54,57.13,51.4,41.42,31.22,
						34.76,54.01,38.79,47.59,49.1,27.66,41.03,36.73,48.65,
						28.12,46.62,35.57,32.98,35,26.07,23.77,39.73,40.57,
						31.65,31.21,36.32,20.45,21.93,26.02,27.34,23.49,
						46.94,30.5,33.8,24.23,21.4,27.94,32.24,40.57,25.07,
						19.42,22.39,18.42,46.96,23.72,26.41,26.97,36.76,
						40.32,35.02,29.47,30.2,31,38.11,38.18,36.31,21.03,
						30.86,36.07,28.66,29.08,37.28,15.28,24.17,22.31,30.17,
						25.53,19.85,35.37,44.6,17.23,13.47,26.33,35.02,32.09,
						24.81,19.33,28.77,24.26,31.98,25.73,24.86,16.28,
						34.51,15.23,39.72,40.8,26.06,35.76,34.76,16.13,44.04,
						18.03,19.65,32.62,35.59,39.43,14.18,35.24,40.13,
						41.82,35.45,36.07,43.67,24.61,20.9,21.9,18.79,27.61,
						27.21,26.61,29.77,20.59,27.53,13.82,33.2,25,33.1,36.65,
						18.63,14.87,22.2,36.81,25.53,24.62,26.25,18.21,28.08,
						19.42,29.79,32.8,35.99,28.32,27.79,35.88,29.06,36.28,
						14.1,36.63,37.49,26.9,18.58,38.48,24.48,18.95,33.55,
						14.24,29.04,32.51,25.63,22.22,19,32.73,15.16,13.9,
						27.2,32.01,29.27,33,13.74,20.42,27.32,18.23,35.35,
						28.48,9.08,24.62,20.12,35.26,19.92,31.02,16.49,12.16,
						30.7,31.22,34.65,13.13,27.51,33.2,31.57,14.1,33.42,
						17.44,10.12,24.42,9.82,23.39,30.93,15.03,21.67,31.09,
						33.29,22.61,26.89,23.48,8.38,27.81,32.35,23.84]

	fig, axs = plt.subplots(1,2,layout="constrained")

	quantidade_amigos = Counter(numeros_amigos)
	xs = range(len(quantidade_amigos))
	ys = [quantidade_amigos[x] for x in xs]
	axs[0].bar(xs,ys)
	axs[0].set_title("Número de Amigos")
	axs[0].set_xlabel("Número de Amigos")
	axs[0].set_ylabel("Número de Pessoas")

	axs[1].bar(range(len(numeros_amigos)),numeros_amigos)
	axs[1].set_title("Tempo Diário")
	axs[1].set_xlabel("Número de pessoas")
	axs[1].set_ylabel("Tempo Diário")

	fig.suptitle("Histogramas")
	plt.savefig(path + "graficos/" + "cap_05_Histogramas.png")
	plt.show()

	numeros_pontos = len(numeros_amigos)
	maior_numero_amigos = max(numeros_amigos)
	menor_numero_amigos = min(numeros_amigos)
	Ordem_crescente = sorted(numeros_amigos)
	menor_numero_amigos = Ordem_crescente[0]
	segundo_numero_amigos = Ordem_crescente[1]
	segundo_numero_amigos = Ordem_crescente[-2]

	print("\nCorrelação e Covariancia (Com Outlier)")
	print(f"\t Correlação: {correlacao(numeros_amigos,minutos_diarios)}")
	print(f"\t Covariancia: {covariancia(numeros_amigos,minutos_diarios)}")

	# gráfico de dispersão
	fig, axs = plt.subplots(1,2,layout="constrained")

	axs[0].scatter(numeros_amigos,minutos_diarios)
	axs[0].set_title("Com valor Discrepante")
	axs[0].set_xlabel("Números de Amigos")
	axs[0].set_ylabel("Minutos por dia")

	outlier = numeros_amigos.index(100)
	numeros_amigos = [ x for i, x in enumerate(numeros_amigos) if i != outlier]
	minutos_diarios = [ x for i, x in enumerate(minutos_diarios) if i != outlier]

	axs[1].scatter(numeros_amigos,minutos_diarios)
	axs[1].set_title("Sem valor Discrepante")
	axs[1].set_xlabel("Números de Amigos")
	axs[1].set_ylabel("Minutos por dia")

	fig.suptitle("Correlação")
	plt.savefig(path + "graficos/" + "cap_05_Dispersão.png")
	plt.show()

	print("\nCorrelação e Covariancia (Sem Outlier)")
	print(f"\t Correlação: {correlacao(numeros_amigos,minutos_diarios)}")
	print(f"\t Covariancia: {covariancia(numeros_amigos,minutos_diarios)}")
