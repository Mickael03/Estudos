import math
import random
import matplotlib.pyplot as plt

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

def normal_probabilidade_acima(lo:float, mu:float=0, sigma:float=1)->float:
	"""Retorna a probabilidade de z estar acima de lo"""
	return 1 - normal_acumulada(lo, mu, sigma)

def normal_probabilidade_entre(lo:float, hi:float, mu:float=0, sigma:float=1)->float:
	"""Retorna a probabilidade de z estar entre lo e hi"""
	return normal_acumulada(hi, mu, sigma) - normal_acumulada(lo, mu, sigma)

def normal_probabilidade_fora(lo:float, hi:float, mu:float=0, sigma:float=1)->float:
	"""Retorna a probabilidade de z estar fora de lo e hi"""
	return 1 - normal_probabilidade_entre(lo, hi, mu, sigma)

def normal_limite_superior(probabilidade:float, mu:float=0, sigma:float=1)->float:
	"""retorna z para que p(Z <= z) = probabilidade"""
	return inversa_normal(probabilidade, mu, sigma)
	
def normal_limite_inferior(probabilidade:float, mu:float=0, sigma:float=1)->float:
	"""retorna z para que p(Z >= z) = probabilidade"""
	return inversa_normal(1 - probabilidade, mu, sigma)

def normal_limites_bilaterais(probabilidade:float, mu:float=0, sigma:float=1)->float:
	"""retorna os limites simétricos (sobre a média) que contêm a probabilidade específica"""
	tail_probabilidade = (1 - probabilidade) / 2
	superior = normal_limite_superior(tail_probabilidade, mu, sigma)
	inferior = normal_limite_inferior(tail_probabilidade, mu, sigma)
	return inferior, superior

def p_valor(x:float, mu:float=0, sigma:float=1)->float:
	if x >= mu:
		return 2 * normal_probabilidade_acima(x, mu, sigma)
	else:
		return 2 * normal_acumulada(x, mu, sigma)

def executar_experimente()->list[bool]:
	"""lança uma moeda 1000 vezes, True = cara, False = coroa"""
	return [random.random() < 0.5 for _ in range(1000)]

def rejeitar_equidade(experiment: list[bool])->bool:
	"""usando 5% dos níveis de significância"""
	num_heads = len([flip for flip in experiment if flip])
	return num_heads < 469 or num_heads > 531

def estima_parametros(N: int, n: int)->tuple:
	"""
	Retorna a estimativa de p e sigma para uma distribuição binomial com N ensaios e n sucessos
	Parâmetros
	----------
	N : int
		Número de ensaios
	n : int
		Número de sucessos
	
	Retorna
	----------
	tupla : (p, sigma)
			p - Estimativa de probabilidade de sucesso
			sigma - Estimativa do desvio padrão
	"""
	p = n / N
	sigma = math.sqrt(p * (1 - p) / N)
	return p, sigma

def teste_A_B_estatistica(N_A: int, n_A: int, N_B: int, n_B: int)->float:
	"""
	Retorna a estatística de teste para um teste A/B
	Parâmetros
	----------
		N_A : int
			Número de ensaios para o grupo A
		n_A : int
			Número de sucessos para o grupo A
		N_B : int
			Número de ensaios para o grupo B
		n_B : int
			Número de sucessos para o grupo B
	Retorna
	----------
		float
			Estatística de teste para o teste A/B
	"""
	p_A, sigma_A = estima_parametros(N_A, n_A)
	p_B, sigma_B = estima_parametros(N_B, n_B)
	return (p_B - p_A) / math.sqrt(sigma_A ** 2 + sigma_B ** 2)

def distribuicao_Beta(alpha: float, beta: float)->float:
		"""uma constante normalizada para que a probabilidade total seja 1
		Paramêtros
		----------
		alpha : float
			Parâmetro alpha da distribuição Beta (alpha > 0)
		beta : float
			Parâmetro beta da distribuição Beta (beta > 0)
		Retorna
		----------
		float
			Constante normalizada para a distribuição Beta
		"""
		return math.gamma(alpha) * math.gamma(beta) / math.gamma(alpha + beta)
	
def beta_pdf(x: float, alpha: float, beta: float)->float:
	"""Função de densidade de probabilidade para a distribuição Beta
	Parâmetros
	----------
	x : float
		Valor para o qual calcular a densidade de probabilidade, intervalo [0,1]
	alpha : float
		Parâmetro alpha da distribuição Beta (alpha > 0)
	beta : float
		Parâmetro beta da distribuição Beta (beta > 0)
	Retorna
	----------
	float
		Densidade de probabilidade para o valor x
	"""
	if x < 0 or x > 1:
		return 0
	return x ** (alpha - 1) * (1 - x) ** (beta - 1) / distribuicao_Beta(alpha, beta)

if __name__ == "__main__":

	# Caminho absoluto
	path = "R:/Livros/Data Science do Zero/arquivos/graficos/"

	mu, sigma = aproximacao_normal_para_binomial(1000,0.5)
	print(f"mi: {mu}, sigma: {sigma}")

	# 95% dos limites baseados na premissa p é 0,5
	lo, hi = normal_limites_bilaterais(0.95, mu, sigma)
	print(f"Limites para 95% de confiança: {lo:.2f}, {hi:.2f}")

	# mi e sigma reais baseados em p = 0,55
	mu_1, sigma_1 = aproximacao_normal_para_binomial(1000, 0.55)
	print(f"mi: {mu_1}, sigma: {sigma_1}")

	# um erro tipo 2 significa que falhamos ao rejeitar a hipótese nula
	# que acontecerá quando X ainda estiver em nosso intervalo original
	type_2_probability = normal_probabilidade_entre(lo, hi, mu_1, sigma_1)
	print(f"Probabilidade de erro do tipo 2: {type_2_probability:.3f}")
	power = 1 - type_2_probability
	print(f"Power: {power:.3f}")

	hi = normal_limite_superior(0.95, mu, sigma)
	type_2_probability = normal_acumulada(hi, mu_1, sigma_1)
	print(f"Probabilidade de erro do tipo 2 para teste unilateral: {type_2_probability:.3f}")
	power = 1 - type_2_probability
	print(f"Power para teste unilateral: {power:.3f}")

	print(f"mi: {mu}, sigma: {sigma}")
	print(f"p-valor para 529: {p_valor(529, mu, sigma):.3f}")

	# Simulação 
	count = 0
	for _ in range(100000):
		num_heads = sum(1 if random.random() < 0.5 else 0 
				  			for _ in range(1000)
							)
		if num_heads >= 530 or num_heads <= 470:
			count += 1
	print(count / 100000)

	print(f"mi: {mu}, sigma: {sigma}")
	print(f"p-valor para 529: {p_valor(531.5, mu, sigma):.3f}")

	p_value_superior = normal_probabilidade_acima(524.5, mu, sigma)
	p_value_inferior = normal_acumulada(526.5, mu, sigma)
	print(f"p-valor para teste unilateral superior: {p_value_superior:.3f}")
	print(f"p-valor para teste unilateral inferior: {p_value_inferior:.3f}")
	
	p_hat = 525 / 1000
	mu = p_hat
	sigma = math.sqrt(p_hat * (1 - p_hat) / 1000)
	lo, hi = normal_limites_bilaterais(0.95, mu, sigma)
	print(f"mi: {mu}, sigma: {sigma}: {lo:.2f}, {hi:.2f}")
	p_hat = 540 / 1000
	mu = p_hat
	sigma = math.sqrt(p_hat * (1 - p_hat) / 1000)
	lo, hi = normal_limites_bilaterais(0.95, mu, sigma)
	print(f"mi: {mu}, sigma: {sigma}: {lo:.2f}, {hi:.2f}")

	# Simulação para testar a moeda
	random.seed(0)
	experiments = [executar_experimente() for _ in range(1000)]
	num_rejections = len([experiment
					   		for experiment in experiments
					   			if rejeitar_equidade(experiment)])
	print(num_rejections)

	# Executando o teste A/B
	z = teste_A_B_estatistica(1000, 200, 1000, 180)
	print(f"Estatística de teste A/B: {z:.2f}")
	print(f"p-valor para teste A/B: {p_valor(z):.3f}")
	z = teste_A_B_estatistica(1000, 200, 1000, 150)
	print(f"Estatística de teste A/B: {z:.2f}")
	print(f"p-valor para teste A/B: {p_valor(z):.3f}")

	# Inferência Bayesiana

	x_vals = [x/100 for x in range(101)]

	plt.plot(x_vals, [beta_pdf(x, 1, 1) for x in x_vals], label="Beta(1,1)", linestyle='-')
	plt.plot(x_vals, [beta_pdf(x, 10, 10) for x in x_vals], label="Beta(10,10)", linestyle='--')
	plt.plot(x_vals, [beta_pdf(x, 4, 16) for x in x_vals], label="Beta(4,16)", linestyle=':')
	plt.plot(x_vals, [beta_pdf(x, 16, 4) for x in x_vals], label="Beta(16,4)", linestyle='-.')
	plt.legend()
	plt.savefig(path + "cap_07_Distribuições Beta.png")
	plt.show()

	plt.plot(x_vals, [beta_pdf(x, 4, 8) for x in x_vals], label="Beta(4,8)", linestyle='-')
	plt.plot(x_vals, [beta_pdf(x, 23, 27) for x in x_vals], label="Beta(23,27)", linestyle='--')
	plt.plot(x_vals, [beta_pdf(x, 33, 17) for x in x_vals], label="Beta(33,17)", linestyle=':')
	plt.legend()
	plt.savefig(path + "cap_07_Distribuições Beta - Posteriores.png")
	plt.show()

	
	# Comparando as distribuições Beta

	fig, axes = plt.subplots(1, 2, figsize=(12, 5))

	# Primeiro gráfico
	axes[0].plot(x_vals, [beta_pdf(x, 50, 50) for x in x_vals], label="Beta(50,50)", linestyle='-')
	axes[0].plot(x_vals, [beta_pdf(x, 20, 20) for x in x_vals], label="Beta(20,20)", linestyle='--')
	axes[0].plot(x_vals, [beta_pdf(x, 30, 10) for x in x_vals], label="Beta(30,10)", linestyle=':')
	axes[0].legend()
	axes[0].set_title("A Priores")

	# Segundo gráfico
	axes[1].plot(x_vals, [beta_pdf(x, 4, 8) for x in x_vals], label="Beta(4,8)", linestyle='-')
	axes[1].plot(x_vals, [beta_pdf(x, 23, 27) for x in x_vals], label="Beta(23,27)", linestyle='--')
	axes[1].plot(x_vals, [beta_pdf(x, 33, 17) for x in x_vals], label="Beta(33,17)", linestyle=':')
	axes[1].legend()
	axes[1].set_title("A Posteriore")

	fig.suptitle("Comparações entre Distribuições Beta")
	plt.tight_layout()
	plt.savefig(path + "cap_07_Distribuições Beta - Comparação.png")
	plt.show()