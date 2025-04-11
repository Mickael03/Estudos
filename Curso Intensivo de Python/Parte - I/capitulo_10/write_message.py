path = 'c:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

filename = path + 'programming.txt'

#Criar uym arquivo novo e toda vez que utilizamos 'w' e sobreescrito o arquivo original
with open(filename,'w') as file_object:
    file_object.write('I love programming.')

with open(filename,'w') as file_object:
    file_object.write('I love programming.')
    file_object.write('I love creating new games.')

with open(filename,'w') as file_object:
    file_object.write('I love programming.\n')
    file_object.write('I love creating new games.\n')

#Modificamos o arquivo original
with open(filename,'a') as file_object:
    file_object.write('I also love finfing meaning in large datasets.\n')
    file_object.write('I love creating apps that can run in a browser.\n')
