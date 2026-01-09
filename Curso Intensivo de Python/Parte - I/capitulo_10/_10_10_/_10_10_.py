import json

# Caminho dos arquivos
path = 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

# Abrir o arquivo txt
with open(path + 'Little Women.txt', encoding='utf-8') as file_object:
    texto = file_object.read().lower()

palavras = ''
for palavra in texto:
    
    if palavra.isalpha() or palavra.isspace():
        palavras += palavra

lista_palavras = palavras.split()

with open('lista_palavras.json', 'w') as f_obj:
                json.dump(lista_palavras,f_obj)

def metodo_um (lista_palavras):
    dicionario = {}
    for palavra in lista_palavras:
        if palavras not in dicionario.keys():
             dicionario[palavra] = lista_palavras.count(palavra)
    with open('Um.json', 'w') as f_obj:
                json.dump(dicionario,f_obj)
    return dicionario

def metodo_dois (lista_palavras):
    dicionario = {}
    while len(lista_palavras) != 0:
        if lista_palavras[0] not in dicionario.keys():
            dicionario[lista_palavras[0]] = lista_palavras.count(lista_palavras[0])
        lista_palavras = [palavra for palavra in lista_palavras if palavra not in dicionario.keys()]
    with open('Dois.json', 'w') as f_obj:
                json.dump(dicionario,f_obj)
    return dicionario

metodo_um(lista_palavras)
metodo_dois(lista_palavras)