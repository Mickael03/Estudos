pessoa_0 = {'first_name':'Mickael', 'last_name':'José', 'age':30, 'city':'Bonito'}
pessoa_1 = {'first_name':'Tiago', 'last_name':'Murilo', 'age':3, 'city':'Barra'}
pessoa_2 = {'first_name':'Miguel', 'last_name':'José', 'age':1, 'city':'Bonito'}

people = [pessoa_0, pessoa_1, pessoa_2]
for pessoa in people:
    for key, value in pessoa.items():
        print(key + ': ' + str(value))
    print('\n')