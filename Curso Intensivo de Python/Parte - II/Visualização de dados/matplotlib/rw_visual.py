import matplotlib.pyplot as plt

from randow_walk import RandomWalk

# Continua criando novos passeios enquanto o programa estiver ativo
while True:

    # Cria um passeio aleatório e plota os pontos
    rw = RandomWalk(5000)
    rw.fill_walk()
    point_numbers = list(range(rw.num_points))

    # Define o tamanho da janela de plotagem
    plt.figure(dpi=128, figsize=(5,3))

    # Criar o scatter
    plt.scatter(rw.x_values, rw.y_values,
                c=point_numbers, cmap=plt.cm.Blues, edgecolors='none',
                s=1)
    
    # Enfatiza o primeiro e o último ponto
    plt.scatter(0, 0,
                c='green', edgecolors='none', s=100)
    plt.scatter(rw.x_values[-1], rw.y_values[-1],
                c='red', edgecolors='none', s=100)
    
    # Remove todos os eixos de uma vez
    plt.axis('off')

    # Plotar o scatter
    plt.show()

    keep_running = input("Make another walk? (y/n): ")

    if keep_running == 'n':
        break