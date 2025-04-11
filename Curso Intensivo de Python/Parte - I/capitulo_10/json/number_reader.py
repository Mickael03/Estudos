import json

file_path= 'C://Users//Mickael//OneDrive//Projects//Curso Intensivo de Python//python_work//capitulo_10//json//'
filename = 'number.json'

with open(file_path + filename) as f_obj:
    numbers = json.load(f_obj)

print(numbers)