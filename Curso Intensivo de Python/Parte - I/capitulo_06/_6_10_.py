numeros = {'Fernanda':[1,2], 'gustavo':[3], 'Maria':[4,5,6], 'Kel':[7,8,9,10]}
for pessoa in numeros.keys():
    print(pessoa.title() + 'tem o número favorito: ')
    for numero in numeros[pessoa]:
        print('\t' + str(numero))

        numeros = {'Fernanda':[1,2], 'gustavo':[3], 'Maria':[4,5,6], 'Kel':[7,8,9,10]}
for pessoa in numeros.keys():
    print(pessoa.title() + ' tem o número favorito: ')
    for numero in numeros[pessoa]:
        print('\t' + str(numero))
