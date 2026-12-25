import matplotlib.pyplot as plt
import random
import cap_04

from functools import partial

def quociente_de_diferenca(f, x, h) -> float:
    return (f(x+h) - f(x)) / h

def quadrado(x: float) -> float:
    """Quadrado de um número"""
    return x * x

def derivada(x:float)->float:
    """Derivada da função quadrática x^2"""
    return 2 * x
    
def partial_difference_quotient(f, v, i, h):
	"""computa o i-ésimo quociente diferencial parcial de f em v"""
	w = [v_j + (h if j == i else 0)
			for j, v_j in enumerate(v)]
	return (f(w) - f(v)) / h

def estimado_gradiente(f, v, h=0.00001):
	return [partial_difference_quotient(f, v, i, h)
					for i, _ in enumerate(v)]
					
def step(v, direction, step_size):
	"""move step_size na direção a partir de v"""
	return [v_i + step_size * direction_i
				for v_i, direction_i in zip(v, direction)]

def sum_of_squares_gradient(v):
	return [2 * v_i for v_i in v]

def safe(f):
    """retorna uma nova função que é igual a f,
    exceto que ele exibe infinito como saída toda vez que f produz um erro"""
    def safe_f(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except:
            return float('inf')
    return safe_f

def negate(f):
	"""retorna uma função que, para qualquer entrada, x retorna -f(x)"""
	return lambda *args, **kwargs: -f(*args, **kwargs)

def minimize_batch(target_fn, gradient_fn, theta_0, tolerance=0.000001):
    """usa o gradiente descendente para encontrar theta que minimize a função alvo"""
    step_sizes = [100, 10, 1, 0.1, 0.01, 0.001, 0.0001, 0.00001]
    theta = theta_0  # ajusta theta para o valor inicial
    target_fn = safe(target_fn)  # versão segura de target_fn
    value = target_fn(theta)  # valor que estamos minimizando
    while True:
        gradient = gradient_fn(theta)
        next_thetas = [step(theta, gradient, -step_size)
                       for step_size in step_sizes]
        # escolhe aquele que minimiza a função de erro
        next_theta = min(next_thetas, key=target_fn)
        next_value = target_fn(next_theta)
        # para se estivermos “convergindo”
        if abs(value - next_value) < tolerance:
            return theta
        else:
            theta, value = next_theta, next_value

def negate_all(f):
	"""o mesmo quando f retorna uma lista de números"""
	return lambda *args, **kwargs: [-y for y in f(*args, **kwargs)]

def maximize_batch(target_fn, gradient_fn, theta_0, tolerance=0.000001):
	return minimize_batch(negate(target_fn),
                       	negate_all(gradient_fn),
                        theta_0,
                        tolerance)

def in_random_order(data):
	"""gerador retorna os elementos do dado em ordem aleatória"""
	indexes = [i for i, _ in enumerate(data)]
	random.shuffle(indexes)
	for i in indexes:
		yield data[i]

def minimize_stochastic(target_fn, gradient_fn, x, y, theta_0, alpha_0=0.01):
	data = zip(x, y)
	theta = theta_0
	alpha = alpha_0
	min_theta, min_value = None, float("inf")
	iterations_with_no_improvement = 0
	while iterations_with_no_improvement < 100:
		value = sum( target_fn(x_i, y_i, theta) for x_i, y_i in data )
		if value < min_value:
			min_theta, min_value = theta, value
			iterations_with_no_improvement = 0
			alpha = alpha_0
		else:
			iterations_with_no_improvement += 1
			alpha *= 0.9
	for x_i, y_i in in_random_order(data):
		gradient_i = gradient_fn(x_i, y_i, theta)
		theta = cap_04.subtracao_vetorial(theta, cap_04.multiplicacao_escalar(alpha, gradient_i))
	return min_theta

def maximize_stochastic(target_fn, gradient_fn, x, y, theta_0, alpha_0=0.01):
	return minimize_stochastic(negate(target_fn),
								negate_all(gradient_fn),
								x, y, theta_0, alpha_0)

if __name__ == "__main__":
	
	# Caminho absoluto
	path = "R:/Livros/Data Science do Zero/arquivos/"
	
	# Derivadas Reais VS Estimadas
	derivada_estimate = partial(quociente_de_diferenca, quadrado, h=0.00001)
	x = range(-10, 10)
	plt.plot(x, [derivada(xi) for xi in x], 'rx', label='Derivada')
	plt.plot(x, [derivada_estimate(xi) for xi in x], 'b+', label='Estimado')
	plt.title("Derivadas vs. Estimado")
	plt.legend()
	plt.savefig(path + "graficos/" + "cap_08_Derivadas Reais Vs Estimadas.png")
	plt.show()
	
	# escolhe um ponto inicial aleatório
	v = [random.randint(-10,10) for i in range(3)]
	tolerance = 0.0000001
	while True:
		gradient = sum_of_squares_gradient(v)
		next_v = step(v, gradient, -0.01)
		if cap_04.distancia(next_v, v) < tolerance:
			break
		v = next_v

	step_sizes = [100, 10, 1, 0.1, 0.01, 0.001, 0.0001, 0.00001]

