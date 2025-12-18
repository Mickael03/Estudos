import pygal

from die import Die

# Cria dos dados D6 e um D10
die_1 = Die()
die_2 = Die(10)

# Faz alguns lançamentos e armazena os resultados em uma lista
results = [] # Amarzena os resultados

for roll_num in range(50000): # Resultado de cada lançamento
    result = die_1.roll() + die_2.roll()
    results.append(result)

# Analisa os resultados
frequencies = []
max_result = die_1.num_sides + die_2.num_sides
for value in range(2, max_result + 1):
    frequency = results.count(value)
    frequencies.append(frequency)

# visualiza os resultados
hist = pygal.Bar()
hist._title = "Results of rolling a D6 and D10 50,000 times."
hist.x_labels = [str(i) for i in range(2,17)]
hist._x_title = "Result"
hist._y_title = "Frequency of Result"
hist.add('D6 + D10', frequencies)
hist.render_to_file('different_dice.svg')

# Todos os resultados
print(f'Resultados de cada lançamento: {results}')
print(f'Frequência dos resultados: {frequencies}')