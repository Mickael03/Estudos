import json

def read(numero_favorito = 'numero_favorito.json',
         path = 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_11_/'):
    
    with open(path + numero_favorito, 'r') as f_obj:
        numero = json.load(f_obj)
    return numero