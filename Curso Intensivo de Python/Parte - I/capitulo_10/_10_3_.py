path = 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

nome = input('Insirar seu nome: ')

with open(path + 'guest.txt','a') as file_object:
    file_object.write(nome + '\n')