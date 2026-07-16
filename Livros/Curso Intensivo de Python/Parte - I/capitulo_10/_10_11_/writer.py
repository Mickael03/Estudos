import json

def writer(numero_favorito = 'numero_favorito.json'):

    numero = input('Qual é seu número favorito?: ')
    try:
        with open(numero_favorito, 'w') as f_obj:
            json.dump(numero,f_obj)
    except ValueError:
        print('Insirar um valor númerico')