import math
import random
import matplotlib.pyplot as plt

from collections import Counter

def random_kid()-> str:
	"""Retorna 'Menino' ou 'Menina' com probabilidade igual."""
	return random.choice(["Menino","Menina"])
	
def simulacao(n: int = 10000, seed: int | None = 0) -> tuple[int, int, int]:
    """Simula n famílias com dois filhos e retorna contadores:
    (ambos_meninas, mais_velho_menina, qualquer_menina)."""
    if seed is not None:
        random.seed(seed)

    ambos_meninas = 0
    mais_velho_menina = 0
    qualquer_menina = 0

    for _ in range(n):
        mais_jovem = random_kid()
        mais_velho = random_kid()
        if mais_velho == "Menina":
            mais_velho_menina += 1
        if mais_velho == "Menina" and mais_jovem == "Menina":
            ambos_meninas += 1
        if mais_velho == "Menina" or mais_jovem == "Menina":
            qualquer_menina += 1

    return ambos_meninas, mais_velho_menina, qualquer_menina

def uniforme(x:float)->float:
	"""Função de densidade uniforme"""
	return 1 if x >=0 and x <1 else 0

def uniforme_acumulada(x:float)->float:
	"""Retorna a probabilidade de uma variável aleatória uniforme ser <= x"""
	if x < 0:
		return 0
	elif x < 1:
		return x
	else:
		return 1

def normal(x:float, mu:float=0, sigma:float=1)->float:
	"""Densidade da Normal N(mu, sigma^2)."""
	constante = math.sqrt(2*math.pi)*sigma
	expoente = -((x - mu) ** 2) / (2 * sigma ** 2)
	return math.exp(expoente)/constante

def normal_acumulada(x:float, mu:float=0, sigma:float=1)->float:
	"""Retorna a probabilidade acumulada de um função de densidade normal"""
	return (1 + math.erf((x - mu) / math.sqrt(2) / sigma)) / 2
	
def inversa_normal(p:float, mu:float=0, sigma:float=1, tolerancia:float=0.00001):
	"""
    Retorna z tal que CDF(z) = p para N(mu, sigma^2).
    Implementação por busca binária na normal padrão.

    Parâmetros
    - p: probabilidade alvo (0 < p < 1)
    - mu: média
    - sigma: desvio padrão (sigma > 0)
    - tolerancia: precisão no eixo z (diferença entre hi e low)
    - max_iter: limite de iterações para evitar loop infinito
    - cdf: função CDF da distribuição padrão (permite injeção para testes)

    Retorna
    - valor z tal que CDF((z - mu)/sigma) ≈ p
    """
	if mu != 0 or sigma != 1:
		return mu + sigma * inversa_normal(p, tolerancia=tolerancia)
	low_z, low_p = -10.0, 0
	hi_z, hi_p = 10.0, 1
	while hi_z - low_z > tolerancia:
		mid_z = (low_z + hi_z) / 2
		mid_p = normal_acumulada(mid_z)
		if mid_p < p:
			low_z, low_p = mid_z, mid_p
		elif mid_p > p:
			hi_z, hi_p = mid_z, mid_p
		else:
			break
	return mid_z

def bernoulli_ensaio(p:float)->int:
	"""
	Executa um ensaio de Bernoulli
	
	Parâmetros
	----------
	p : float
		Probabilidade de sucesso, no intervalo [0, 1]
	
	Retorna
	-------
	int
        1 se o ensaio resultar em sucesso (com probabilidade p),
        0 caso contrário (com probabilidade 1 - p).
        """
	return 1 if random.random() < p else 0
	
def binomial(n:int, p:float)->int:
	"""
    Simula uma variável aleatória Binomial(n, p).

    A distribuição binomial representa o número de sucessos em `n` ensaios
    independentes de Bernoulli, cada um com probabilidade `p` de sucesso.

    Parâmetros
    ----------
    n : int
        Número de ensaios independentes.
    p : float
        Probabilidade de sucesso em cada ensaio, no intervalo [0, 1].

    Retorna
    -------
    int
        Número de sucessos obtidos nos ensaios.
    """
	return sum(bernoulli_ensaio(p) for _ in range(n))
	
def aproximacao_normal_para_binomial(n:int,p:float)->tuple:
	"""
	Encontra mi e sigma que corresponde a um distribuição Binomial(n,p)
	Parâmetros
	----------
	n : int
		Número de ensaios
	p : float
		Prabobilidade de sucesso, intervalo [0,1].
	
	Return
	----------
	tupla : (mi, sigma)
			mi - Média da distribuição Binominal
			sigma - Desvio padrão da distribuição Binominal
	"""
	mi = p*n
	sigma = math.sqrt(p*(1-p)*n)
	return mi, sigma
	
if __name__ == "__main__": # Garante somente a execução diretamente
	
	# Caminho absoluto
	path = "R:/Livros/Data Science do Zero/arquivos/"

	ambos_meninas, mais_velho_menina, qualquer_menina = simulacao()
	print(f"P(Ambos Meninas|Mais velho): {ambos_meninas/mais_velho_menina}")
	print(f"P(Ambos Meninas|qualquer_menina): {ambos_meninas/qualquer_menina}")
	
	# Função de distribuiçaõ acumulada (Função Uniforme)
	xs = [(i/10)-1 for i in range(30)]
	ys = [uniforme_acumulada(i) for i in xs]
	plt.plot(xs,ys)
	plt.yticks([0.25*(i-1) for i in range(7)])
	plt.title("A função de distribuição acumulada uniforme")
	plt.savefig(path + "graficos/" + "cap_06_Distribuição acumulada uniforme.png")
	plt.show()
	
	# Funções de densidade de probabilidade normal
	xs = [x / 10.0 for x in range(-50, 50)]
	plt.plot(xs,[normal(x,sigma=1) for x in xs],'-',label='mu=0,sigma=1')
	plt.plot(xs,[normal(x,sigma=2) for x in xs],'--',label='mu=0,sigma=2')
	plt.plot(xs,[normal(x,sigma=0.5) for x in xs],':',label='mu=0,sigma=0.5')
	plt.plot(xs,[normal(x,mu=-1) for x in xs],'-.',label='mu=-1,sigma=1')
	plt.title("Diversas Funções de Densidade de Probabilidade Normais")
	plt.legend()
	plt.savefig(path + "graficos/" + "cap_06_Diversas Funções de Densidade de Probabilidade Normais.png")
	plt.show()
	
	# Funções de distribuição acumulada (Funções Normais)
	xs = [x / 10.0 for x in range(-50, 50)]
	plt.plot(xs,[normal_acumulada(x,sigma=1) for x in xs],'-',label='mu=0,sigma=1')
	plt.plot(xs,[normal_acumulada(x,sigma=2) for x in xs],'--',label='mu=0,sigma=2')
	plt.plot(xs,[normal_acumulada(x,sigma=0.5) for x in xs],':',label='mu=0,sigma=0.5')
	plt.plot(xs,[normal_acumulada(x,mu=-1) for x in xs],'-.',label='mu=-1,sigma=1')
	plt.title("Diversas Funções de Densidade de Distribuição Cumulativa")
	plt.legend(loc=4)
	plt.savefig(path + "graficos/" + "cap_06_Diversas Funções de Densidade de Distribuição Cumulativa.png")
	plt.show()
	
	# Distribuição Normal VS Aproximação Normal
	p, n, numero_pontos = 0.75, 100, 10000
	dados = [binomial(n,p) for _ in range(numero_pontos)]
	histograma = Counter(dados)
	plt.bar([x for x in histograma.keys()],
			[v/numero_pontos for v in histograma.values()],
			label="Distribuição Binominal"
			)
	mi, sigma = aproximacao_normal_para_binomial(n, p)
	xs = range(min(dados), max(dados)+1)
	ys = [normal_acumulada(i+0.5, mi, sigma)-normal_acumulada(i-0.5, mi, sigma)
			for i in xs]
	plt.plot(xs,ys, color='r', label="Aproximação Normal")
	plt.title("Distribuição Binomial VS Aproximação Normal")
	plt.savefig(path + "graficos/" + "cap_06_Distribuição Binomial VS Aproximação Normal.png")
	plt.legend()
	plt.show()
