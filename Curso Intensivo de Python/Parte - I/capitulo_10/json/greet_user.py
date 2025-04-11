import json

file_path= 'C://Users//Mickael//OneDrive//Projects//Curso Intensivo de Python//python_work//capitulo_10//json//'

filename = 'username.json'

path = file_path + filename

with open(path) as f_obj:
    username = json.load(f_obj)

print('Welcome back, ' + username + '!')