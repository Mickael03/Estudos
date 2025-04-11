file_path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

file_path_cats = file_path + 'cats.txt'
file_path_dogs = file_path + 'dogs.txt'


try:
    with open(file_path_cats) as file_object:
        cats = file_object.read()

    print('Lista dos nomes dos cats:')
    for cat in cats.replace(' ','').split():
        print('\t' + cat)

    with open(file_path_dogs) as file_object:
        dogs = file_object.read()
    print('\nLista dos nomes dos Dogs:')
    for dog in dogs.replace(' ','').split():
        print('\t' + dog)

except FileNotFoundError:
    print('Ooobs, arquio não encontrado!')