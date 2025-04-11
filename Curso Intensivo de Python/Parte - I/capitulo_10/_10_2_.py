file_path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'
file_path = file_path + 'learning_python.txt'

with open(file_path) as file_object:
    contents = file_object.read()

contents = contents.replace('Python','------')

print(contents)