players = ['charles', 'martina', 'michael','florence', 'eli']

messagem = 'Os três primeiros itens da lista são:'
print(messagem)
for item in players[:3]:
    print(item)

print('\n')
messagem_01 = 'Os três itens do meio da lista são:'
for item in players[1:4]:
    print(item)

print('\n')
for item in players[-3:]:
    print(item)