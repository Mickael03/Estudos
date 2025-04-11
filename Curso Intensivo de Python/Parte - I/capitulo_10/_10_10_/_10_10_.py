import json

path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_10_/'
file_path = path + 'Little Women.txt'

with open(file_path,encoding='utf-8') as file_object:
    texto = file_object.read().lower()

palavras = ''
for palavra in texto:
    
    if palavra.isalpha() or palavra.isspace():
        palavras += palavra

lista_palavras = palavras.split()

with open(path + 'lista_palavras.json', 'w') as f_obj:
                json.dump(lista_palavras,f_obj)

def metodo_um (lista_palavras):
    path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_10_/'
    dicionario = {}
    for palavra in lista_palavras:
        if palavras not in dicionario.keys():
             dicionario[palavra] = lista_palavras.count(palavra)
    with open(path + 'Um.json', 'w') as f_obj:
                json.dump(dicionario,f_obj)

def metodo_dois (lista_palavras):
    path= 'C:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/_10_10_/'
    dicionario = {}
    while len(lista_palavras) != 0:
        if lista_palavras[0] not in dicionario.keys():
            dicionario[lista_palavras[0]] = lista_palavras.count(lista_palavras[0])
        lista_palavras = [palavra for palavra in lista_palavras if palavra not in dicionario.keys()]
    with open(path + 'Dois.json', 'w') as f_obj:
                json.dump(dicionario,f_obj)

metodo_um(lista_palavras)
metodo_dois(lista_palavras)