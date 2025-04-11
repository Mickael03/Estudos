file_path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'
file_path = file_path + 'pi_digits.txt'

with open(file_path) as file_object:
    contents = file_object.read()

print(contents)
print(contents.rstrip())
print('\n-----\n')

with open(file_path) as file_object:
    for line in file_object:
        print(line.rstrip())

lines = file_object.readlines()
for line in lines:
    print(line.rstrip())