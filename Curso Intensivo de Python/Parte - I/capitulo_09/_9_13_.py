from collections import OrderedDict
glossario = {'laço':'repetição','variavel':'desconhecido','lista':'agrupamento','tipo':'dado'}

for palavra, significado in glossario.items():
    print(palavra + ": " + significado)

new_glossario = OrderedDict()
new_glossario['laço'] = 'repetição'
new_glossario['variavel'] = 'desconhecido'
new_glossario['lista'] = 'agrupamento'
new_glossario['tipo'] = 'dado'
print(new_glossario)
