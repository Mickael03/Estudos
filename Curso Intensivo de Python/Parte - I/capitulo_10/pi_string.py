path= 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

with open(path + 'pi_digits.txt') as file_object:
    lines = file_object.readlines()

pi_string = ''

for line in lines:
    pi_string += line.rstrip()

print(pi_string)
print(len(pi_string))
print('.........\n\n')

with open(path + 'pi_digits.txt') as file_object:
    lines = file_object.readlines()

pi_string = ''

for line in lines:
    pi_string += line.strip()

print(pi_string)
print(len(pi_string))
print('.........\n\n')

with open(path + 'pi_million_digits.txt') as file_object:
    lines = file_object.readlines()

pi_string = ''

for line in lines:
    pi_string += line.strip()

print(pi_string[:52])
print(len(pi_string))
print('.........\n\n')

birthday = input('Enter your birthday, in the form mmddyy: ')
if birthday in pi_string:
    print('Your birthday appears in the first million digits on pi!')
else:
    print('Your birthday dois not appear in the first million digits of pi.')