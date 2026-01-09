path= 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

file_cats = path + 'cats.txt'
file_dogs = path + 'dogs.txt'

paths = [file_cats,file_dogs]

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
