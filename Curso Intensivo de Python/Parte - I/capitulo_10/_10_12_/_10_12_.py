import json

def read(numero_favorito = 'numero_favorito.json',
         path = 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_12_/'):
    
    with open(path + numero_favorito, 'r') as f_obj:
        numero = json.load(f_obj)
    return numero

def writer(numero_favorito = 'numero_favorito.json',
           path = 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_12_/'):

    numero = input('Qual é seu número favorito?: ')
    try:
        with open(path + numero_favorito, 'w') as f_obj:
            json.dump(numero,f_obj)
    except ValueError:
        print('Insirar um valor númérico')

active = True

while active:
    numero = input('Para sair aperter (q): ')
    
    if numero.lower() == 'q':
        active = False
    else:
        writer()

print('Seu número favorito é :\n\t' + read())