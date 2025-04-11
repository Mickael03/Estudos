import json

def writer(numero_favorito = 'numero_favorito.json',
           path = 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_11_/'):

    numero = input('Qual é seu número favorito?: ')
    try:
        with open(path + numero_favorito, 'w') as f_obj:
            json.dump(numero,f_obj)
    except ValueError:
        print('Insirar um valor númérico')