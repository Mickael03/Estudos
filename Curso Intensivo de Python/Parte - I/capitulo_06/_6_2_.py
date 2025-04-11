numeros = {'Fernanda':1, 'gustavo':2, 'Maria':6, 'Kel':6}
for pessoa in numeros.keys():
    print(pessoa.title() + 'tem o número favorito: ' + str(numeros[pessoa]))