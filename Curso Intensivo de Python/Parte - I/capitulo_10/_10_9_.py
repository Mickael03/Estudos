file_path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

file_path_cats = file_path + 'cats.txt'
file_path_dogs = file_path + 'dogs.txt'

paths = [file_path_cats,file_path_dogs]

def leitura(path):
    try:
        with open(path) as file_object:
            texto = file_object.read()
            for _ in texto.replace(' ','').split():
                print('\t' + _)
    except FileNotFoundError:
        print('Ooobs, arquio não encontrado!')


for path in paths:
    texto = leitura(path)
