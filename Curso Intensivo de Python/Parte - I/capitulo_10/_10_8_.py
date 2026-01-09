path= 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

path_cats = path + 'cats.txt'
path_dogs = path + 'dogs.txt'


try:
    with open(path_cats) as file_object:
        cats = file_object.read()

    print('Lista dos nomes dos cats:')
    for cat in cats.replace(' ','').split():
        print('\t' + cat)

    with open(path_dogs) as file_object:
        dogs = file_object.read()
    print('\nLista dos nomes dos Dogs:')
    for dog in dogs.replace(' ','').split():
        print('\t' + dog)

except FileNotFoundError:
    print('Ooobs, arquio não encontrado!')