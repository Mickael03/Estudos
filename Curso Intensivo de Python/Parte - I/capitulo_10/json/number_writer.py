import json

file_path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/json/'

filename = 'number.json'

file_path = file_path + filename

numbers = [2,3,5,7,11,13,17]

with open(file_path, 'w') as f_obj:
    json.dump(numbers,f_obj)
