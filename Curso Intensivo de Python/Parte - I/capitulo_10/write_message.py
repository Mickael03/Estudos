path = 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

#Criar uym arquivo novo e toda vez que utilizamos 'w' e sobreescrito o arquivo original
with open(path + 'programming.txt','w') as file_object:
    file_object.write('I love programming.')

with open(path + 'programming.txt','w') as file_object:
    file_object.write('I love programming.')
    file_object.write('I love creating new games.')

with open(path + 'programming.txt','w') as file_object:
    file_object.write('I love programming.\n')
    file_object.write('I love creating new games.\n')

#Modificamos o arquivo original
with open(path + 'programming.txt','a') as file_object:
    file_object.write('I also love finfing meaning in large datasets.\n')
    file_object.write('I love creating apps that can run in a browser.\n')
