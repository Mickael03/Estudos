pessoas = ['Thiago', 'Carlos', 'gustavo']

messagem = 'Você está convidado para meu aniversário'

print('Óla, '+ pessoas[0] + ':\n' + messagem)
print('Óla, '+ pessoas[1] + ':\n' + messagem)
print('Óla, '+ pessoas[2] + ':\n' + messagem)

messagem_1 = 'Não podera comparecer'
print(messagem_1 + ': ' + pessoas[1])

messagem_2 = 'Sera chamando no seu lugar:'
pessoa_4 = 'Raul'
print(messagem_2 + ': ' + pessoa_4)

pessoas[1] = pessoa_4
print('Óla, '+ pessoas[0] + ':\n' + messagem)
print('Óla, '+ pessoas[1] + ':\n' + messagem)
print('Óla, '+ pessoas[2] + ':\n' + messagem)