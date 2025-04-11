pessoas = ['Thiago', 'Carlos', 'gustavo']

messagem = 'Quantidade de pessoas inicialmente convidadas para aniversário:'
print(messagem + ' ' + str(len(pessoas)) + '\n')

#Novos convidados, encontrados na mesa de jantar
mesa_de_jantar = ['Chaves', 'tito', 'lia']

#Adicionado os pessoal ma mesa as pessoas
pessoas.insert(0,mesa_de_jantar[0])
pessoas.insert(2,mesa_de_jantar[1])
pessoas.append(mesa_de_jantar[2])

messagem_1 = 'Quantidade de pessoas convidadas para aniversário depois do encontro na mesa de jantar:'
print(messagem_1 + ' ' + str(len(pessoas)) + '\n')

messagem_2 = 'Quantidade de pessoas que serão retiradas na festa:'
print(messagem_2 + ' ' + str(4) + '\n')

#Retirando as pessoas da lista
pessoas.pop(0)
pessoas.pop(0)
pessoas.pop(0)
pessoas.pop(0)

messagem_3 = 'Quantidade de pessoas totais no aniversário:'
print(messagem_3 + ' ' + str(len(pessoas)) + '\n')