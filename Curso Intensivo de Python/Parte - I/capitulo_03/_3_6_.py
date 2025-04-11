pessoas = ['Thiago', 'Carlos', 'gustavo']

messagem = 'Você está convidado para meu aniversário'

print('Óla, '+ pessoas[0] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[1] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[2] + ':\n' + messagem + '\n')

#Novos convidados, encontrados na mesa de jantar
mesa_de_jantar = ['Chaves', 'tito', 'lia']

#Adicionado os pessoal ma mesa as pessoas
pessoas.insert(0,mesa_de_jantar[0])
pessoas.insert(2,mesa_de_jantar[1])
pessoas.append(mesa_de_jantar[2])

print(pessoas)

print('Óla, '+ pessoas[0] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[1] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[2] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[3] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[4] + ':\n' + messagem + '\n')
print('Óla, '+ pessoas[5] + ':\n' + messagem + '\n')