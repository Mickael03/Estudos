pratos = ('Arroz', 'Feijão', 'Carne', 'Cuscuz', 'Batata')

print('Pratos oferecidos:')
for prato in pratos:
    print(prato)

'''Erro, o programa não aceita a mudança abaixo

pratos[2] = 'Salada'
'''
novos_pratos = list(pratos)
novos_pratos.append(pratos[3])
novos_pratos.append(pratos[1])
novos_pratos[3] = 'Salada'
novos_pratos[1] = 'Sorvete'

print('\nPratos oferecidos:')
for prato in pratos:
    print(prato)