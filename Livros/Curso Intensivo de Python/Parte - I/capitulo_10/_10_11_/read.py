import json

def read(numero_favorito = 'numero_favorito.json'):
    
    with open(numero_favorito, 'r') as f_obj:
        numero = json.load(f_obj)
    return numero

print(f'Meu número favorito e: {read()}')