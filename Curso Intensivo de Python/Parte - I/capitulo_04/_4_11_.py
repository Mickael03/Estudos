pizzas = ['Calabresa', 'Portuguesa', 'Doce']

friend_pizzas = pizzas[:]
friend_pizzas.append('Italiana')

print('\nMinhas pizzas favoritas são: ')
for item in pizzas:
    print(item)

print('\nAs pizzas favoritas de meu amigo são:')
for item in friend_pizzas:
    print(item)