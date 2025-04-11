pessoas = ['Thiago', 'Carlos', 'gustavo']

messagem = 'Você está convidado para meu aniversário'

#Novos convidados, encontrados na mesa de jantar
mesa_de_jantar = ['Chaves', 'tito', 'lia']

#Adicionado os pessoal ma mesa as pessoas
pessoas.insert(0,mesa_de_jantar[0])
pessoas.insert(2,mesa_de_jantar[1])
pessoas.append(mesa_de_jantar[2])

messagem_1 = 'Lista de pessoas convidadas: ' 
print(messagem_1 + str(pessoas) + '\n')

messagem_2 = 'Você não tem espaço suficiente, vai ter que retirar 4 convidados'
print(messagem_2)

messagem_3 = 'Pessoas que serão retiradas:'
print(messagem_3)
print('\t' + pessoas[0])
pessoas.pop(0)
print('\t' + pessoas[0])
pessoas.pop(0)
print('\t' + pessoas[0])
pessoas.pop(0)
print('\t' + pessoas[0])
pessoas.pop(0)

messagem_4 = 'Pessoas que estarão no anivesário: '
print('\n' + messagem_4)
print('\t' + pessoas[0].title())
print('\t' + pessoas[1].title())