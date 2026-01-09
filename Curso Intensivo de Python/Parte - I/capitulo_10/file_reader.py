path= 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

with open(path + 'pi_digits.txt') as file_object:
    contents = file_object.read()

print(contents)
print(contents.rstrip())
print('\n-----\n')

with open(path + 'pi_digits.txt') as file_object:
    for line in file_object:
        print(line.rstrip())

lines = file_object.readlines()
for line in lines:
    print(line.rstrip())