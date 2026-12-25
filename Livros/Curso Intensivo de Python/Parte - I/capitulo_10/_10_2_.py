path = 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

with open(path + 'learning_python.txt') as file_object:
    contents = file_object.read()

contents = contents.replace('Python','------')

print(contents)